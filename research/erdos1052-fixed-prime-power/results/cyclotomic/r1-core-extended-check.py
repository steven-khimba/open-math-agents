#!/usr/bin/env python3
"""Replay additional exact charge exclusions in the residual even-core family."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
CASES = {
    17: {22: 1420095},
    53: {
        26: 597, 37: 1366, 48: 4049, 59: 625, 63: 149, 67: 1070,
        70: 80, 71: 3706, 74: 275, 81: 122, 85: 593, 92: 188, 93: 11261,
    },
}


def replay():
    search = run_path(str(ROOT / "r1-core-charge-check.py"))["integer_search"]
    for q, cases in CASES.items():
        for charge, expected in cases.items():
            nodes, complete = search(q, charge)
            assert nodes == expected and not complete, (q, charge, nodes, complete)
            print(f"q={q}, w={charge}: {nodes} prefixes, no even exponent.", flush=True)

    def gain_lanes(q, first, last):
        return {
            w for w in range(first, last + 1)
            if Fraction(1 << (q**w).bit_length(), q**w) < Fraction(5, 4)
        }

    assert gain_lanes(17, 22, 30) == {22}
    assert gain_lanes(53, 23, 77) <= set(CASES[53]) | {23, 30, 34, 41, 45, 52, 56}


if __name__ == "__main__":
    replay()
