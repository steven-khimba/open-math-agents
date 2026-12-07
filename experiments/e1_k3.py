#!/usr/bin/env python3
"""E1 -- boundary K = 3: exact support-closure checks.

Setting.  N is unitary perfect, R the repeated odd bases, T the terminals of
its simple-supplier forest, K = |R| + |T| = 3.  The boundary-three note shows
the shape is (|R|,|T|) = (1,2) or (2,1).

For the (1,2) shape the note proves 2^a + 1 = p^H with H = 1 or
(a,p,H) = (3,3,2), and bounds the *saturated* exponents by e < 3p (e < 54 at
p=3).  The remaining one-layer families are e = 2^s or e an odd prime.

Method (exact, for a fixed p and e).  In a solution with R = {p} the support
is {p} u S with every q in S simple (exponent 1).  Closure forces S to be
exactly the closure of the odd prime factors of p^e+1 under q -> odd factors
of q+1.  For every support prime r the valuation identity must hold:

    e_r = v_r(2^a+1) + sum_{components c} v_r(c+1),

with e_p = e and e_r = 1 for r in S.  Any deviation excludes (p,e).  Edges
strictly decrease (r | q+1, r odd, r < q), so the closure terminates.  This
is a rigorous local exclusion for each (p,e) for which p^e+1 can be
factored exactly.

The scan is bounded by FACTOR_LIMIT: p^e <= FACTOR_LIMIT, because exact
factorisation of p^e+1 is required.  It is not a proof for unbounded e.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn

FACTOR_LIMIT = 10**18
MAX_SUPPORT = 500


def closure_check(a: int, repeated: dict[int, int], seed_fac: dict[int, int],
                  max_support: int = MAX_SUPPORT) -> dict:
    """Check the exact valuation identities for a prescribed component set.

    repeated: {p: e} for the repeated bases (exponent e >= 2).
    seed_fac: odd prime factorisation of 2^a+1.
    Returns a dict with 'ok', 'support', 'supply', 'terminals', 'reason'.
    """
    supply: dict[int, int] = {q: v for q, v in seed_fac.items()}
    seen: set[int] = set(repeated)
    components: list[tuple[int, int]] = [(p, e) for p, e in repeated.items()]
    stack: list[tuple[int, int]] = list(components)

    while stack:
        p, e = stack.pop()
        val = p**e + 1
        fac = upn.factorization(val)
        for r, v in fac.items():
            if r == 2:
                continue
            supply[r] = supply.get(r, 0) + v
            if r not in seen:
                if len(seen) >= max_support:
                    return {"ok": False, "reason": "support cap", "support": sorted(seen)}
                seen.add(r)
                stack.append((r, 1))

    terminals = []
    for r in seen:
        if r in repeated:
            continue
        if upn.odd_part(r + 1) == 1:
            terminals.append(r)

    reasons = []
    for r in seen:
        target = repeated.get(r, 1)
        actual = supply.get(r, 0)
        if actual != target:
            reasons.append(f"v_{r}: supply {actual} != exponent {target}")
    return {
        "ok": not reasons,
        "reason": "; ".join(reasons),
        "support": sorted(seen),
        "terminals": sorted(terminals),
        "terminal_count": len(terminals),
        "supply": {str(k): v for k, v in sorted(supply.items())},
    }


def scan_one_repeated(
    p: int,
    a: int,
    e_values,
    factor_limit: int = FACTOR_LIMIT,
) -> dict:
    """Scan exponents e for the (1,2) shape at repeated base p."""
    seed = 2**a + 1
    seed_fac = {q: v for q, v in upn.factorization(seed).items() if q != 2}
    out = {"p": p, "a": a, "seed": str(seed), "seed_factorization": {str(q): v for q, v in seed_fac.items()},
           "excluded": [], "survivors": [], "skipped_large": []}
    for e in e_values:
        if p**e > factor_limit:
            out["skipped_large"].append(e)
            continue
        res = closure_check(a, {p: e}, seed_fac)
        rec = {"e": e, "ok": res["ok"], "reason": res.get("reason", ""),
               "terminal_count": res.get("terminal_count")}
        if res["ok"] and res.get("terminal_count") == 2:
            rec["support"] = res["support"]
            out["survivors"].append(rec)
        elif res["ok"]:
            rec["reason"] = f"terminal count {res.get('terminal_count')} != 2"
            out["excluded"].append(rec)
        else:
            out["excluded"].append(rec)
    return out


def fermat_cases(a_max: int = 16):
    """Yield (p, a, note) for 2^a+1 = p^H.

    H=1 gives p = 2^a+1 a Fermat prime, a = 2^t.
    H=2 gives 2^a+1 = p^2, only (a,p) = (3,3).
    """
    t = 0
    while 2**t <= a_max:
        a = 2**t
        p = 2**a + 1
        if upn.is_prime(p):
            yield p, a, "H=1 Fermat"
        t += 1
    yield 3, 3, "H=2"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--e-max", type=int, default=40)
    parser.add_argument("--factor-limit", type=int, default=FACTOR_LIMIT)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e1-k3-one-repeat.json",
    )
    args = parser.parse_args()

    report = {
        "experiment": "E1-k3-one-repeat-closure",
        "factor_limit": args.factor_limit,
        "e_max": args.e_max,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cases": [],
    }
    for p, a, note in fermat_cases():
        res = scan_one_repeated(p, a, range(2, args.e_max + 1), args.factor_limit)
        res["note"] = note
        report["cases"].append(res)
        print(
            f"p={p} a={a} ({note}): excluded={len(res['excluded'])} "
            f"survivors={len(res['survivors'])} skipped={len(res['skipped_large'])}",
            flush=True,
        )
        for s in res["survivors"]:
            print(f"    SURVIVOR e={s['e']} support={s['support']}", flush=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
