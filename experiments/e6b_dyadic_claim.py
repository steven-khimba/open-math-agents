#!/usr/bin/env python3
"""E6b -- computational spot-check of the low-mass dyadic theorem.

erdos1052-low-mass-dyadic-replacement.md proves: if a nontrivial W has
unitary abundance A(W) = sigma*(W)/W an integral power of two and at most
one repeated odd base, then A(W) = 2.

Here we verify the statement exhaustively for all odd W <= N (the even part
is a separate case handled by the same note's bounds).  A counterexample
would be a serious finding, so the script fails loudly.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn


def power_of_two(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-max", type=int, default=10**6)
    args = parser.parse_args()

    from e3a_exhaustive_range import unitary_sigma_sieve

    sigma = unitary_sigma_sieve(args.n_max)
    checked = 0
    dyadic = 0
    violations = []
    for m in range(2, args.n_max + 1):
        s = sigma[m]
        if s % m != 0:
            continue
        k = s // m
        if not power_of_two(k):
            continue
        dyadic += 1
        fac = upn.factorization(m)
        repeated = sum(1 for p, e in fac.items() if p != 2 and e >= 2)
        if repeated <= 1:
            checked += 1
            if k != 2:
                violations.append((m, k, fac))

    print(f"W <= {args.n_max}: {dyadic} with dyadic abundance, "
          f"{checked} with at most one repeated odd base")
    if violations:
        for v in violations[:20]:
            print("VIOLATION:", v)
        raise SystemExit(f"{len(violations)} counterexample(s) to the theorem")
    print("no counterexample: every checked W has abundance exactly 2")


if __name__ == "__main__":
    main()
