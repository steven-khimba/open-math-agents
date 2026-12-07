#!/usr/bin/env python3
"""Odd-part sieve for unitary perfect numbers.

Reformulation.  Write n = 2^a * m with m odd.  Then

    n is unitary perfect
      <=> (2^a + 1) * sigma*(m) = 2^(a+1) * m
      <=> sigma*(m)/m = T_a := 2^(a+1)/(2^a+1) = 2 - 2/(2^a+1).

With the deficiency d(m) = 2m - sigma*(m) this is

    m = d(m) * (2^a + 1) / 2,

so m is the odd part of a unitary perfect number exactly when

    d(m) > 0,   d(m) | 2m,   and   2m/d(m) - 1 is a power of two 2^a.

This is an exact, support-free characterisation: it does not need any bound
on the size of the prime-power components.  The sieve computes sigma*(m) for
all odd m <= M and reports every candidate, each re-verified with a full
unitary-perfection check of n = 2^a * m.

Memory: one int64 array of (M+1)/2 entries.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn


def odd_primes_upto(M: int) -> np.ndarray:
    """Return all odd primes <= M."""
    return np.array(upn.primes_up_to(M), dtype=np.int64)[1:]


def sigma_star_odd(M: int) -> np.ndarray:
    """Return sigma*(m) for m = 1, 3, 5, ..., indexed by (m-1)/2."""
    size = (M + 1) // 2
    sigma = np.ones(size, dtype=np.int64)
    for p in odd_primes_upto(M):
        p = int(p)
        pe = p
        while pe <= M:
            mult = pe + 1
            start = (pe - 1) // 2
            sigma[start::pe] *= mult
            if pe * p <= M:
                start2 = (pe * p - 1) // 2
                sigma[start2::pe * p] //= mult
            pe *= p
    return sigma


def power_of_two(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0


def candidates(M: int, sigma: np.ndarray) -> list[dict]:
    """Return all odd m <= M that are the odd part of a unitary perfect n."""
    ks = np.nonzero(sigma)[0]
    out: list[dict] = []
    # Process in blocks to bound memory.
    block = 5_000_000
    for lo in range(0, len(ks), block):
        chunk = ks[lo : lo + block]
        m = 2 * chunk.astype(np.int64) + 1
        s = sigma[chunk]
        d = 2 * m - s
        m2 = 2 * m
        safe_d = np.where(d > 0, d, 1)
        valid = (d > 0) & (m2 % safe_d == 0)
        u = np.where(valid, m2 // safe_d - 1, 0)
        # power of two and >= 2
        pow2 = (u >= 2) & ((u & (u - 1)) == 0)
        for mm, uu in zip(m[pow2].tolist(), u[pow2].tolist()):
            a = uu.bit_length() - 1
            n = (2**a) * mm
            cert = upn.check(n)
            out.append(
                {
                    "m": mm,
                    "a": a,
                    "n": str(n),
                    "deficiency": 2 * mm - int(sigma[(mm - 1) // 2]),
                    "verified": cert["ok"],
                }
            )
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m-max", type=int, default=10**8)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "m-sieve.json",
    )
    args = parser.parse_args()
    t = time.time()
    sigma = sigma_star_odd(args.m_max)
    t_sieve = time.time() - t
    cands = candidates(args.m_max, sigma)
    report = {
        "experiment": "odd-part-sieve",
        "m_max": args.m_max,
        "sieve_seconds": round(t_sieve, 1),
        "total_seconds": round(time.time() - t, 1),
        "candidates": cands,
        "all_verified": all(c["verified"] for c in cands),
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    import json

    args.out.write_text(json.dumps(report, indent=2))
    for c in cands:
        print(f"m={c['m']} a={c['a']} n={c['n'][:60]} verified={c['verified']}")
    print(f"sieve {t_sieve:.1f}s, total {report['total_seconds']}s, {len(cands)} candidates")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
