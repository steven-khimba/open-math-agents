#!/usr/bin/env python3
"""E2-lite -- solver-driven fixed-width search.

For each binary exponent a and each width w (number of odd prime-power
components), enumerate every unitary perfect number in the box

    all odd components <= B,   at most w components,

with the exact binary ILP.  This is the computational counterpart of the
width-9 frontier: unlike the prose case analysis, the SAT/UNSAT verdict is
over all topologies simultaneously.

The box bound is B = max(10^6, largest odd prime factor of 2^a+1): any
solution whose components are all <= B is found, and a solution with a seed
prime above B is automatically outside the box.  Every solution is
re-verified exactly.

A width is "closed in range" if no solution appears for any a in the range
(and the solver returned OPTIMAL / INFEASIBLE, not UNKNOWN).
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


def run(a_values, widths, box_floor: int, time_limit: float, workers: int) -> dict:
    report = {
        "experiment": "E2-lite-width-search",
        "box_floor": box_floor,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cases": [],
    }
    for a in a_values:
        seed = {p: e for p, e in upn.factorization(2**a + 1).items() if p != 2}
        bound = max(box_floor, max(seed))
        inst = ilp.build_instance(a=a, bound=bound)
        for w in widths:
            t = time.time()
            res = ilp.solve_one(
                inst,
                time_limit=time_limit,
                workers=workers,
                max_components=w,
                max_solutions=50,
            )
            case = {
                "a": a,
                "width": w,
                "bound": bound,
                "status": res["status"],
                "solutions_found": res["solutions_found"],
                "elapsed_seconds": round(time.time() - t, 3),
                "solutions": [
                    {
                        "n": s["n"],
                        "components": s["components"],
                        "verified": s["verification"]["ok"],
                    }
                    for s in res["solutions"]
                ],
            }
            report["cases"].append(case)
            if case["solutions_found"]:
                desc = ", ".join(
                    ("..." if len(s["n"]) > 20 else s["n"]) for s in case["solutions"]
                )
                print(f"a={a:2d} w<={w:2d}: {desc}", flush=True)
            elif res["status"] == "UNKNOWN":
                print(f"a={a:2d} w<={w:2d}: UNKNOWN (time limit)", flush=True)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--a-min", type=int, default=1)
    parser.add_argument("--a-max", type=int, default=40)
    parser.add_argument("--w-max", type=int, default=10)
    parser.add_argument("--box-floor", type=int, default=10**6)
    parser.add_argument("--time-limit", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e2-width-search.json",
    )
    args = parser.parse_args()
    report = run(
        range(args.a_min, args.a_max + 1),
        range(1, args.w_max + 1),
        args.box_floor,
        args.time_limit,
        args.workers,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2))
    # summary per width
    for w in range(1, args.w_max + 1):
        cases = [c for c in report["cases"] if c["width"] == w]
        sols = sum(c["solutions_found"] for c in cases)
        unknowns = sum(1 for c in cases if c["status"] == "UNKNOWN")
        print(f"width <= {w:2d}: solutions={sols} unknown={unknowns}")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
