#!/usr/bin/env python3
"""Seed-aware box for the two-repeated-primes question (strategy A).

The plain box at B = 10^6 excludes every a for which 2^a + 1 has a prime
factor above B, because that prime must be a component base.  This script
adds such a large seed prime P as a column with its exact seed exponent s
(no supply), provided the odd part of P^s + 1 is B-smooth, and extends the
closure accordingly.  Exponents where that fails are reported as
incomplete rather than as exclusions.

The question is whether any unitary perfect number in the box has two or
more repeated odd primes.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn
from ilp import IlpInstance, solve_one


def seed_aware_instance(a: int, bound: int) -> IlpInstance:
    seed = {p: e for p, e in upn.factorization(2**a + 1).items() if p != 2}
    large = {p: e for p, e in seed.items() if p > bound}
    if not large:
        inst = None  # caller falls back to the plain instance
        return inst  # type: ignore[return-value]

    # every large seed prime needs a B-smooth successor
    extra_start: set[int] = set()
    for P, s in large.items():
        odd = {p for p in upn.factorization(P**s + 1) if p != 2}
        if not all(p <= bound for p in odd):
            return IlpInstance(
                a=a,
                bound=bound,
                rows=[],
                columns=[],
                immediate_exclusion=(
                    f"large seed prime {P} has a successor factor above {bound}"
                ),
            )
        extra_start |= odd
    extra_start |= set(large)

    # closure from the small seed primes plus the extra starting primes
    closed: set[int] = {p for p in seed if p <= bound} | extra_start
    frontier = sorted(closed)
    while frontier:
        p = frontier.pop()
        if p > bound:
            continue  # large seed prime: only its seed exponent is a column
        q = p
        while q <= bound:
            for r in upn.factorization(q + 1):
                if r != 2 and r not in closed:
                    closed.add(r)
                    frontier.append(r)
            q *= p
    closure = sorted(closed)

    columns: list[tuple[int, int]] = []
    for p in closure:
        if p > bound:
            columns.append((p, seed[p]))
            continue
        q = p
        e = 1
        while q <= bound:
            columns.append((p, e))
            q *= p
            e += 1
    columns.sort()

    coeffs: dict[int, dict[tuple[int, int], int]] = {q: {} for q in closure}
    for (p, e) in columns:
        val = p**e + 1
        for q, v in upn.factorization(val).items():
            if q == 2:
                continue
            if q not in coeffs:
                return IlpInstance(
                    a=a,
                    bound=bound,
                    rows=[],
                    columns=[],
                    immediate_exclusion=(
                        f"successor of {p}^{e} has factor {q} outside the closure"
                    ),
                )
            coeffs[q][(p, e)] = coeffs[q].get((p, e), 0) + v
        coeffs[p][(p, e)] = coeffs[p].get((p, e), 0) - e

    rhs = {q: -seed.get(q, 0) for q in closure}
    return IlpInstance(
        a=a,
        bound=bound,
        rows=closure,
        columns=columns,
        coeffs=coeffs,
        rhs=rhs,
        seed_valuations={q: seed.get(q, 0) for q in closure},
        closure=closure,
    )


def main() -> None:
    import argparse
    import ilp

    ap = argparse.ArgumentParser()
    ap.add_argument("--repeats", type=int, default=2)
    ap.add_argument("--bound", type=int, default=10**6)
    args = ap.parse_args()
    bound = args.bound
    report = {
        "experiment": f"e14-seed-aware-repeats-{args.repeats}",
        "bound": bound,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cases": [],
    }
    for a in range(1, 41):
        seed = {p: e for p, e in upn.factorization(2**a + 1).items() if p != 2}
        if all(p <= bound for p in seed):
            inst = ilp.build_instance(a=a, bound=bound)
            kind = "plain"
        else:
            inst = seed_aware_instance(a, bound)
            kind = "seed-aware"
        res = solve_one(inst, time_limit=120, workers=8, repeated_count=args.repeats, max_solutions=5)
        case = {
            "a": a,
            "kind": kind,
            "status": res["status"],
            "immediate_exclusion": res["immediate_exclusion"],
            "columns": res["columns"],
            "rows": res["rows"],
            "solutions": [
                {
                    "n": s["n"],
                    "repeated": upn.repeated_bases(int(s["n"])),
                    "verified": s["verification"]["ok"],
                }
                for s in res["solutions"]
            ],
        }
        report["cases"].append(case)
        print(
            f"a={a:2d} {kind:11s} status={res['status']:20s} "
            f"solutions={res['solutions_found']}"
            + (f"  [{res['immediate_exclusion']}]" if res["immediate_exclusion"] else ""),
            flush=True,
        )
    out = Path(__file__).resolve().parent / "reports" / f"e14-seed-aware-repeats-{args.repeats}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
