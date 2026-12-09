#!/usr/bin/env python3
"""Segmented odd-part sieve for unitary perfect numbers.

Mathematical setup (see m_sieve.py).  Write n = 2^a * m with m odd.  Then

    n is unitary perfect
      <=> sigma*(m)/m = 2 - 2/(2^a + 1),

and with the deficiency d(m) = 2m - sigma*(m) this is equivalent to

    d(m) > 0,   d(m) | 2m,   and   2m/d(m) - 1 = 2^a   (a >= 1).

The sieve computes sigma*(m) exactly for all odd m <= M in memory-bounded
segments of int64 numpy arrays (S odd numbers per segment).

For a segment of odd m in [lo, hi) we keep

    sigma[i]    = prod (p^k + 1) over small prime powers p^k || m,
    residual[i] = m / prod (p^k) over the same small prime powers,

where "small" means p <= isqrt(M).  Every remaining cofactor is either 1 or a
single prime q > isqrt(M) with exponent exactly 1 (a product of two such
primes would exceed M), hence

    sigma*(m) = sigma[i] * (residual[i] + 1)   (or sigma[i] if residual == 1).

This is exactly the usual odd-prime-power sieve -- for every p^k <= M
multiply the multiples of p^k by p^k + 1 and divide the multiples of p^(k+1)
by p^k + 1 -- because prime powers with p > isqrt(M) have k = 1 and hit each
multiple at most once, which is precisely what the residual cofactor accounts
for.  The point of the residual is to avoid a per-segment Python loop over the
~10^8 primes up to M, which is what makes M = 4e9 feasible.

All arithmetic is exact integer arithmetic in int64.  The largest possible
sigma*(m) for m <= M is < prod_{p | m} p/(p-1) * M < 3.1 * M (the product is
maximised at 3*5*7*11*13*17*19*23 = 223092870), so for M = 4e9 the values stay
below 1.3e10, far from int64 overflow; intermediate values in the sieve never
exceed the final sigma*(m).

At the end of every segment a random sample of m is re-checked against
SymPy's factorint-based computation of sigma*(m), and every candidate is
re-verified with the full unitary-perfection check upn.check(n).
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from sympy import factorint

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn


# ---------------------------------------------------------------------------
# Sieve primitives
# ---------------------------------------------------------------------------


def odd_primes_upto(M: int) -> np.ndarray:
    """Return all odd primes <= M as an int64 array."""
    return np.array(upn.primes_up_to(M), dtype=np.int64)[1:]


def first_index(lo: int, mod: int) -> int:
    """Index i >= 0 with lo + 2*i divisible by the odd modulus `mod`.

    `lo` is assumed odd.  Returns the index of the first odd multiple of
    `mod` that is >= lo.
    """
    m0 = ((lo + mod - 1) // mod) * mod
    if m0 % 2 == 0:
        m0 += mod
    return (m0 - lo) // 2


def sieve_segment(
    lo: int, hi: int, primes: np.ndarray, m_max: int
) -> tuple[np.ndarray, np.ndarray]:
    """Sieve the odd numbers lo, lo+2, ..., hi-2 (lo odd, hi odd or lo+2S).

    Returns (sigma, residual) as int64 arrays of length S = (hi - lo) // 2.
    """
    S = (hi - lo) // 2
    sigma = np.ones(S, dtype=np.int64)
    residual = lo + 2 * np.arange(S, dtype=np.int64)
    for p_arr in primes:
        p = int(p_arr)
        pe = p
        while pe <= m_max and pe < hi:
            start = first_index(lo, pe)
            if start >= S:
                break
            mult = pe + 1
            sigma[start::pe] *= mult
            residual[start::pe] //= p
            if pe * p <= m_max:
                start2 = first_index(lo, pe * p)
                if start2 < S:
                    sigma[start2 :: pe * p] //= mult
            pe *= p
    return sigma, residual


def final_sigma(sigma: np.ndarray, residual: np.ndarray) -> np.ndarray:
    """Combine the small-prime sieve with the large prime cofactor."""
    s = sigma.copy()
    big = residual > 1
    s[big] *= residual[big] + 1
    return s


def power_of_two(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0


# ---------------------------------------------------------------------------
# Candidate extraction
# ---------------------------------------------------------------------------


def candidates_in_segment(
    lo: int,
    sigma: np.ndarray,
    residual: np.ndarray,
    block: int = 4_000_000,
) -> list[dict]:
    """Return all odd m in the segment that are the odd part of a UPN.

    Same candidate logic as m_sieve.candidates: d = 2m - sigma*(m) > 0,
    d | 2m, and 2m/d - 1 is a power of two 2^a with a >= 1.  Each candidate is
    re-verified with upn.check(n).
    """
    S = len(sigma)
    out: list[dict] = []
    for b0 in range(0, S, block):
        b1 = min(b0 + block, S)
        m = lo + 2 * np.arange(b0, b1, dtype=np.int64)
        s = final_sigma(sigma[b0:b1], residual[b0:b1])
        d = 2 * m - s
        m2 = 2 * m
        safe_d = np.where(d > 0, d, 1)
        valid = (d > 0) & (m2 % safe_d == 0)
        u = np.where(valid, m2 // safe_d - 1, 0)
        pow2 = (u >= 2) & ((u & (u - 1)) == 0)
        for mm, uu, ss in zip(
            m[pow2].tolist(), u[pow2].tolist(), s[pow2].tolist()
        ):
            a = uu.bit_length() - 1
            n = (2**a) * mm
            cert = upn.check(n)
            out.append(
                {
                    "m": mm,
                    "a": a,
                    "n": str(n),
                    "deficiency": 2 * mm - int(ss),
                    "verified": cert["ok"],
                }
            )
    return out


# ---------------------------------------------------------------------------
# Exactness check against SymPy
# ---------------------------------------------------------------------------


def verify_segment(
    lo: int,
    sigma: np.ndarray,
    residual: np.ndarray,
    root: int,
    samples: int,
    rng: np.random.Generator,
) -> int:
    """Compare sieve values with factorint for a random sample of m.

    Checks both sigma*(m) and the residual cofactor (which must be 1 or the
    unique prime factor of m exceeding `root` = isqrt(M)).  Returns the number
    of m checked; raises AssertionError on any mismatch.
    """
    S = len(sigma)
    n_check = min(samples, S)
    idxs = rng.integers(0, S, size=n_check)
    for i in idxs:
        i = int(i)
        m = lo + 2 * i
        fac = {int(p): int(e) for p, e in factorint(m).items()}
        ref = 1
        for p, e in fac.items():
            ref *= p**e + 1
        res = int(residual[i])
        got = int(sigma[i]) * (res + 1 if res > 1 else 1)
        assert got == ref, (
            f"sigma mismatch at m={m}: sieve={got} factorint={ref}"
        )
        big = [p for p in fac if p > root]
        expected_res = big[0] if big else 1
        assert res == expected_res, (
            f"residual mismatch at m={m}: sieve={res} expected={expected_res}"
        )
        if res > 1:
            assert fac[res] == 1, f"large cofactor not simple at m={m}"
    return n_check


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------


def run(
    m_max: int,
    segment_size: int,
    samples: int,
    seed: int,
    out: Path | None,
    compare: bool,
    log_path: Path | None = None,
) -> dict:
    t_start = time.time()
    root = math.isqrt(m_max)
    primes = odd_primes_upto(root)
    n_odd = (m_max + 1) // 2  # odd m = 1, 3, ..., <= m_max
    rng = np.random.default_rng(seed)

    log_lines: list[str] = []

    def log(msg: str) -> None:
        line = f"[{time.time() - t_start:8.2f}s] {msg}"
        print(line, flush=True)
        log_lines.append(line)

    log(
        f"m_max={m_max} segment={segment_size} odd numbers, "
        f"{len(primes)} odd primes <= isqrt(m_max)={root}, "
        f"{math.ceil(n_odd / segment_size)} segments"
    )

    cands: list[dict] = []
    checked = 0
    t_sieve = 0.0
    n_seg = math.ceil(n_odd / segment_size)
    for seg in range(n_seg):
        i0 = seg * segment_size
        i1 = min(i0 + segment_size, n_odd)
        lo = 2 * i0 + 1
        hi = 2 * i1 + 1  # exclusive
        t = time.time()
        sigma, residual = sieve_segment(lo, hi, primes, m_max)
        t_sieve += time.time() - t
        checked += verify_segment(lo, sigma, residual, root, samples, rng)
        seg_cands = candidates_in_segment(lo, sigma, residual)
        cands.extend(seg_cands)
        log(
            f"segment {seg + 1}/{n_seg} [m {lo}..{hi - 2}] "
            f"sieve {time.time() - t:.2f}s, candidates {len(seg_cands)}, "
            f"sample checks {checked}"
        )
        del sigma, residual

    # Optional comparison with the non-segmented reference implementation.
    compare_info = None
    if compare:
        import m_sieve

        t = time.time()
        ref_sigma = m_sieve.sigma_star_odd(m_max)
        ref_cands = m_sieve.candidates(m_max, ref_sigma)
        ref_ms = sorted(int(c["m"]) for c in ref_cands)
        got_ms = sorted(int(c["m"]) for c in cands)
        identical = ref_ms == got_ms
        compare_info = {
            "reference": "m_sieve.py",
            "reference_m": ref_ms,
            "segmented_m": got_ms,
            "identical": identical,
            "seconds": round(time.time() - t, 1),
        }
        log(f"m_sieve comparison: reference={ref_ms} identical={identical}")
        assert identical, (
            f"segmented candidates {got_ms} != m_sieve {ref_ms}"
        )

    report = {
        "experiment": "odd-part-sieve-segmented",
        "m_max": m_max,
        "segment_odd_numbers": segment_size,
        "segments": n_seg,
        "sieve_seconds": round(t_sieve, 1),
        "total_seconds": round(time.time() - t_start, 1),
        "sample_checks": checked,
        "candidates": cands,
        "all_verified": all(c["verified"] for c in cands),
    }
    if compare_info is not None:
        report["m_sieve_comparison"] = compare_info

    if out is not None:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2))
        log(f"wrote {out}")
    if log_path is not None:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("\n".join(log_lines) + "\n")

    for c in cands:
        print(
            f"m={c['m']} a={c['a']} n={c['n'][:60]} verified={c['verified']}"
        )
    print(
        f"sieve {report['sieve_seconds']}s, total {report['total_seconds']}s, "
        f"{len(cands)} candidates, {checked} sample checks"
    )
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m-max", type=int, default=10**8)
    parser.add_argument(
        "--segment-size",
        type=int,
        default=32_000_000,
        help="odd numbers per segment (default 32M -> 256 MB per array)",
    )
    parser.add_argument(
        "--samples",
        type=int,
        default=200,
        help="random m re-checked with factorint per segment",
    )
    parser.add_argument("--seed", type=int, default=1052)
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="JSON report path (default: reports/m-sieve-segmented.json)",
    )
    parser.add_argument(
        "--log",
        type=Path,
        default=None,
        help="optional log file path",
    )
    parser.add_argument(
        "--compare",
        action="store_true",
        help="compare candidates with m_sieve.py (only for small m-max)",
    )
    args = parser.parse_args()
    out = args.out
    if out is None:
        out = Path(__file__).resolve().parent / "reports" / "m-sieve-segmented.json"
    run(
        m_max=args.m_max,
        segment_size=args.segment_size,
        samples=args.samples,
        seed=args.seed,
        out=out,
        compare=args.compare,
        log_path=args.log,
    )


if __name__ == "__main__":
    main()
