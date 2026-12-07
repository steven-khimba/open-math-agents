#!/usr/bin/env python3
"""E4 -- exact search for unitary perfect numbers with a <= A_MAX.

For each binary exponent a, this builds the exact binary ILP of ilp.py in a
box that bounds every odd prime-power component by B, enumerates every
solution in the box, and re-verifies each solution with exact integer
arithmetic.

The result for a box is one of:

* ``solutions``: the exhaustive list of n with v_2(n) = a and all odd
  components <= B (complete when the solver reported OPTIMAL after
  enumeration);
* ``no solution in the box``: the solver proved INFEASIBLE;
* ``immediate exclusion``: a seed prime of 2^a+1 exceeds B, so no such n
  can exist (a sound, solver-free exclusion);
* ``inconclusive``: the solver hit the time limit.

Every claim is bounded: a box exclusion is not a proof that no n exists.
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


def run(a_values, bound: int, time_limit: float, workers: int, max_solutions: int) -> dict:
    report = {
        "experiment": "E4-upn-ilp-search",
        "bound": bound,
        "time_limit": time_limit,
        "max_solutions": max_solutions,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cases": [],
    }
    for a in a_values:
        t0 = time.time()
        inst = ilp.build_instance(a=a, bound=bound)
        res = ilp.solve_one(
            inst,
            time_limit=time_limit,
            workers=workers,
            max_solutions=max_solutions,
        )
        elapsed = time.time() - t0
        complete = res["status"] == "OPTIMAL" and res["solutions_found"] < max_solutions
        case = {
            "a": a,
            "bound": bound,
            "closure_size": res["closure_size"],
            "columns": res["columns"],
            "rows": res["rows"],
            "status": res["status"],
            "immediate_exclusion": res["immediate_exclusion"],
            "solutions_found": res["solutions_found"],
            "complete_enumeration_in_box": bool(complete),
            "elapsed_seconds": round(elapsed, 3),
            "solutions": [
                {
                    "n": s["n"],
                    "components": s["components"],
                    "verified_unitary_perfect": s["verification"]["ok"],
                }
                for s in res["solutions"]
            ],
        }
        report["cases"].append(case)
        print(
            f"a={a:2d} status={res['status']:<18} found={res['solutions_found']} "
            f"complete={complete} time={elapsed:.2f}s",
            flush=True,
        )
        for s in case["solutions"]:
            n = s["n"]
            short = n if len(n) <= 50 else n[:47] + "..."
            print(f"      n={short} verified={s['verified_unitary_perfect']}", flush=True)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--a-min", type=int, default=1)
    parser.add_argument("--a-max", type=int, default=30)
    parser.add_argument("--bound", type=int, default=10**6)
    parser.add_argument("--time-limit", type=float, default=120.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--max-solutions", type=int, default=20)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e4-upn-search.json",
    )
    args = parser.parse_args()

    report = run(
        range(args.a_min, args.a_max + 1),
        args.bound,
        args.time_limit,
        args.workers,
        args.max_solutions,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2))
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
