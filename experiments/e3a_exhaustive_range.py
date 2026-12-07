#!/usr/bin/env python3
"""E3a -- independent exhaustive search for unitary perfect numbers n <= N.

Uses a linear sieve for sigma*(n), written from the definition
sigma*(n) = prod (p^e + 1) over p^e || n, with no shared code with the ILP
or the SymPy-based core.  This independently confirms the small range.

For n with smallest prime factor p and p^e || n:

    sigma*(n) = sigma*(n / p^e) * (p^e + 1).
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path


def unitary_sigma_sieve(N: int) -> list[int]:
    """Return sigma*[0..N] computed by a linear sieve."""
    sigma = [1] * (N + 1)
    spf = [0] * (N + 1)       # smallest prime factor
    pp = [1] * (N + 1)        # p^e for p = spf(n)
    primes: list[int] = []
    for i in range(2, N + 1):
        if spf[i] == 0:
            spf[i] = i
            pp[i] = i
            primes.append(i)
            sigma[i] = i + 1
        for p in primes:
            m = i * p
            if m > N:
                break
            spf[m] = p
            if i % p == 0:
                pp[m] = pp[i] * p
                sigma[m] = sigma[i // pp[i]] * (pp[m] + 1)
                break
            pp[m] = p
            sigma[m] = sigma[i] * (p + 1)
    return sigma


def search(N: int) -> list[int]:
    sigma = unitary_sigma_sieve(N)
    return [n for n in range(2, N + 1) if sigma[n] == 2 * n]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-max", type=int, default=10**6)
    args = parser.parse_args()
    t = time.time()
    found = search(args.n_max)
    elapsed = time.time() - t
    print(f"exhaustive search n <= {args.n_max}: {found} ({elapsed:.1f}s)")
    expected = [6, 60, 90, 87360]
    assert found == [x for x in expected if x <= args.n_max], (found, expected)


if __name__ == "__main__":
    main()
