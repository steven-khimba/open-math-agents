#!/usr/bin/env python3
"""E11 -- stratify the box search by Xc, the seed-quotient prime count.

Xc = omega(n / (2^a * (2^a + 1))) = number of odd bases whose exponent exceeds
the binary seed's valuation at that base.  The four small known solutions
have Xc <= 2; Wall's number has Xc = 7.  This script runs the exact ILP with
Xc fixed, for each a and each Xc value, and reports which strata are
nonempty and which are empty in the box (with the box and time limits
recorded).  It is bounded evidence, not a proof.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ilp
import upn


def run(a_values, xc_values, bound: int, time_limit: float, workers: int) -> dict:
    report = {
        "experiment": "E11-xc-stratified",
        "bound": bound,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "strata": [],
    }
    for a in a_values:
        inst = ilp.build_instance(a=a, bound=bound)
        for xc in xc_values:
            t = time.time()
            res = ilp.solve_one(
                inst,
                time_limit=time_limit,
                workers=workers,
                quotient_prime_count=xc,
                max_solutions=20,
            )
            entry = {
                "a": a,
                "Xc": xc,
                "status": res["status"],
                "immediate_exclusion": res["immediate_exclusion"],
                "solutions": [
                    {"n": s["n"], "verified": s["verification"]["ok"]}
                    for s in res["solutions"]
                ],
                "elapsed_seconds": round(time.time() - t, 3),
            }
            report["strata"].append(entry)
            if entry["solutions"]:
                desc = ", ".join(
                    ("..." if len(s["n"]) > 20 else s["n"]) for s in entry["solutions"]
                )
                print(f"a={a:2d} Xc={xc}: {desc}", flush=True)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--a-max", type=int, default=40)
    parser.add_argument("--xc-max", type=int, default=10)
    parser.add_argument("--bound", type=int, default=10**6)
    parser.add_argument("--time-limit", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e11-xc-strata.json",
    )
    args = parser.parse_args()
    report = run(
        range(1, args.a_max + 1),
        range(0, args.xc_max + 1),
        args.bound,
        args.time_limit,
        args.workers,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2))
    # Summary: which Xc values occur at all, and which a have no solution.
    by_xc: dict[int, list[int]] = {}
    for s in report["strata"]:
        if s["solutions"]:
            by_xc.setdefault(s["Xc"], []).append(s["a"])
    print("--- nonempty strata by Xc ---")
    for xc in sorted(by_xc):
        print(f"Xc={xc}: a in {by_xc[xc]}")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
