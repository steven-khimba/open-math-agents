#!/usr/bin/env python3
"""E1b -- boundary-size sweep for a <= A_MAX in a fixed component box.

For each binary exponent a and each repeated count k, the exact ILP
enumerates every unitary perfect number in the box with exactly k repeated
odd bases.  For each solution we compute the boundary data

    R = repeated odd bases, T = simple Mersenne terminals, K = |R| + |T|,

and classify the K = 3 shapes (|R|,|T|) = (1,2) or (2,1).  This is a bounded
sweep of the K=3 frontier, not an exclusion beyond the box.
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


def run(a_values, bound: int, max_repeats: int, time_limit: float, workers: int) -> dict:
    report = {
        "experiment": "E1b-boundary-sweep",
        "bound": bound,
        "max_repeats": max_repeats,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cases": [],
    }
    for a in a_values:
        for rep in range(max_repeats + 1):
            inst = ilp.build_instance(a=a, bound=bound)
            res = ilp.solve_one(
                inst,
                time_limit=time_limit,
                workers=workers,
                repeated_count=rep,
                max_solutions=200,
            )
            sols = []
            for s in res["solutions"]:
                n = int(s["n"])
                sols.append(
                    {
                        "n": s["n"],
                        "ok": s["verification"]["ok"],
                        "repeated": upn.repeated_bases(n),
                        "terminals": upn.simple_terminals(n),
                        "K": upn.boundary_size(n),
                    }
                )
            report["cases"].append(
                {
                    "a": a,
                    "repeated_count": rep,
                    "status": res["status"],
                    "immediate_exclusion": res["immediate_exclusion"],
                    "solutions": sols,
                }
            )
            if sols:
                desc = ", ".join(
                    f"{'...' if len(s['n'])>24 else s['n']} K={s['K']} "
                    f"R={s['repeated']} T={len(s['terminals'])}"
                    for s in sols
                )
                print(f"a={a:2d} rep={rep}: {desc}", flush=True)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--a-min", type=int, default=1)
    parser.add_argument("--a-max", type=int, default=30)
    parser.add_argument("--bound", type=int, default=10**6)
    parser.add_argument("--max-repeats", type=int, default=5)
    parser.add_argument("--time-limit", type=float, default=60.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e1b-boundary-sweep.json",
    )
    args = parser.parse_args()
    report = run(
        range(args.a_min, args.a_max + 1),
        args.bound,
        args.max_repeats,
        args.time_limit,
        args.workers,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
