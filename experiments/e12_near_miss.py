#!/usr/bin/env python3
"""E12: near-miss spectrum of the odd-part abundance ratio.

For an odd m write n = 2^a * m.  Unitary perfection of n is equivalent to

    u(m) := 2m / d(m) = 2^a + 1,      d(m) := 2m - sigma*(m),

i.e. to v(m) := u(m) - 1 = sigma*(m) / d(m) being exactly a power of two
2^a with a >= 1.  (The u of the task statement is the abundance ratio 2m/d;
the dyadic quantity that the unitary-perfect condition actually tests is
v = u - 1, so the near-miss metric is measured on v.  Both are reported.)

This experiment sieves sigma*(m) for every odd m <= M and records, for every
m with d(m) > 0 and nearest exponent a >= 1 (a = 0, i.e. v near 1, is not a
valid unitary-perfect exponent and is attained trivially by every large
prime), the relative distance

    rel(m) := |v(m) - 2^a| / 2^a,   a = argmin_b |v(m) - 2^b| / 2^b,

of v(m) to the nearest power of two, together with m, d(m) and a.  It also
counts the m with d(m) | 2m (equivalently d(m) | sigma*(m)) and splits those
into the ones where v is a power of two (the unitary-perfect odd parts) and
the ones that fail only the power-of-two test.

The sieve is exactly the segmented odd-part sieve of m_sieve_segmented.py:
memory-bounded int64 numpy segments with the large-prime residual cofactor.
The vectorised scan uses int64 throughout to locate floor(log2(s/d)) and the
nearest exponent (all shifted values are provably < 2^63); float64 is used
only to rank candidates for exact re-evaluation.  In each segment the entries
with a >= 1 and float64 distance at most the keep-th smallest (keep =
max(1000, 4*top_k), with a 1e-9 margin) are re-evaluated with exact integer /
Fraction arithmetic, and the per-segment top-k is kept; the global top-k is
the exact sort of their union.  The reported ranking and values are exact.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from sympy import factorint

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn
import m_sieve_segmented as seg


# Odd parts of the known unitary perfect numbers that are <= 10^10:
# 6 = 2*3, 60 = 4*15, 90 = 2*45, 87360 = 64*1365.
KNOWN_ODD_PARTS = {3: 1, 15: 2, 45: 1, 1365: 6}


# ---------------------------------------------------------------------------
# Exact per-entry evaluation (used on everything that passes the screen)
# ---------------------------------------------------------------------------


def exact_record(m: int, s: int) -> dict:
    """Exact near-miss data for one odd m with sigma*(m) = s.

    Returns the deficiency d = 2m - s, the exact rationals
    u = 2m/d and v = u - 1 = s/d, the nearest exponent a (minimising the
    relative distance |v - 2^b| / 2^b), and that relative distance.
    """
    d = 2 * m - s
    assert d > 0, "exact_record is only for d(m) > 0"
    u = Fraction(2 * m, d)
    v = u - 1  # = Fraction(s, d)

    # floor(log2(v)), exactly.  v >= 1 always (sigma*(m) >= m + 1 for m > 1,
    # and v = 1 for m = 1), so a0 >= 0.
    a0 = v.numerator.bit_length() - v.denominator.bit_length()
    while Fraction(2) ** a0 > v:
        a0 -= 1
    while Fraction(2) ** (a0 + 1) <= v:
        a0 += 1

    lo = Fraction(2) ** a0
    hi = 2 * lo
    rel_lo = (v - lo) / lo
    rel_hi = (hi - v) / hi
    if rel_lo <= rel_hi:
        a, rel = a0, rel_lo
    else:
        a, rel = a0 + 1, rel_hi

    return {
        "m": m,
        "sigma_star": s,
        "deficiency": d,
        "u": str(u),
        "v": str(v),
        "nearest_exponent_a": a,
        "nearest_power_of_two": 2 ** a,
        "relative_distance": str(rel),
        "relative_distance_float": float(rel),
        "d_divides_2m": (2 * m) % d == 0,
        "a_valid_for_upn": a >= 1,
    }


# ---------------------------------------------------------------------------
# Segment analysis
# ---------------------------------------------------------------------------


def analyse_segment(
    lo: int,
    s: np.ndarray,
    counters: dict,
    top_k: int,
) -> tuple[list[dict], int]:
    """Analyse one segment of odd m = lo, lo+2, ...; return its best records.

    `s` holds sigma*(m) (int64).  All vectorised integer quantities stay
    below 2^63: with d_safe = max(d, 1) and L = 2^floor(log2(s/d_safe)) one
    has L*d_safe <= s <= 3.1 * m_max and 2*L*d_safe <= 2*s.

    The float64 relative distance is only a filter.  Entries are exact-
    evaluated when they are at most the `keep`-th smallest float value (with
    a small margin), and the top `top_k` exact records of the segment are
    returned.  Since a global top-k entry has fewer than k better entries in
    its own segment, the global top-k is contained in the union of the
    per-segment top-k lists.
    """
    S = len(s)
    m = lo + 2 * np.arange(S, dtype=np.int64)
    d = 2 * m - s  # |d| <= 2m

    pos = d > 0
    counters["d_positive"] += int(np.count_nonzero(pos))
    counters["d_zero"] += int(np.count_nonzero(d == 0))
    counters["d_negative"] += int(np.count_nonzero(d < 0))

    d_safe = np.where(pos, d, np.int64(1))

    # d | 2m  <=>  d | s, because s = 2m - d.
    div_mask = pos & (s % d_safe == 0)
    counters["divisible"] += int(np.count_nonzero(div_mask))
    idx_div = np.nonzero(div_mask)[0]
    if idx_div.size:
        q = s[idx_div] // d[idx_div]  # = v(m), an integer here
        pow2 = (q >= 2) & ((q & (q - 1)) == 0)
        is_one = q == 1
        counters["div_pow2"] += int(np.count_nonzero(pow2))
        counters["div_one"] += int(np.count_nonzero(is_one))
        for j in np.nonzero(pow2)[0]:
            mm = int(m[idx_div[j]])
            aa = int(q[j]).bit_length() - 1
            counters["hits"][str(mm)] = aa
        del q, pow2, is_one
    del div_mask, idx_div

    # floor(log2(s/d_safe)) from exact float exponents (s, d < 2^53).
    es = np.frexp(s.astype(np.float64))[1].astype(np.int64)
    ed = np.frexp(d_safe.astype(np.float64))[1].astype(np.int64)
    b = es - ed
    # s/d >= 2^b ?  Written without division; both sides stay < 2^63.
    ge = (s << np.maximum(-b, 0)) >= (d_safe << np.maximum(b, 0))
    a0 = np.where(ge, b, b - 1)
    del es, ed, b, ge

    L = np.left_shift(np.int64(1), a0)
    Ld = L * d_safe
    n_lo = s - Ld  # >= 0
    n_hi = 2 * Ld - s  # > 0
    upper = 2 * n_lo > n_hi
    a = a0 + upper
    num = np.where(upper, n_hi, n_lo)
    den = np.where(upper, 2 * Ld, Ld)
    rel = num.astype(np.float64) / den.astype(np.float64)
    del a0, L, Ld, n_lo, n_hi, upper, num, den

    # a = 0 (v near 1) is not a valid unitary-perfect exponent and is hit by
    # every large prime, so it is excluded from the near-miss ranking.
    mask = pos & (a >= 1)
    del a, pos
    n_masked = int(np.count_nonzero(mask))
    if n_masked == 0:
        return [], 0

    keep = max(1000, 4 * top_k)
    vals = rel[mask]
    kth = min(keep, vals.size) - 1
    thresh = np.partition(vals, kth)[kth]
    del vals
    # Generous margin: the float screen has relative error ~1e-16.
    thresh = thresh * (1.0 + 1e-9) + 1e-300
    idx = np.nonzero(mask & (rel <= thresh))[0]
    del mask, rel

    recs = [exact_record(lo + 2 * int(i), int(s[i])) for i in idx]
    recs.sort(key=lambda r: (Fraction(r["relative_distance"]), r["m"]))
    return recs[:top_k], len(idx)


# ---------------------------------------------------------------------------
# Verification against SymPy factorint
# ---------------------------------------------------------------------------


def verify_record(rec: dict) -> dict:
    """Re-derive one reported record from an independent factorint path."""
    m = rec["m"]
    fac = {int(p): int(e) for p, e in factorint(m).items()}
    s = 1
    for p, e in fac.items():
        s *= p**e + 1
    assert s == rec["sigma_star"], f"sigma* mismatch at m={m}"
    fresh = exact_record(m, s)
    for key in (
        "deficiency",
        "u",
        "v",
        "nearest_exponent_a",
        "nearest_power_of_two",
        "relative_distance",
        "d_divides_2m",
    ):
        assert fresh[key] == rec[key], f"{key} mismatch at m={m}"
    out = {
        "m": m,
        "factorization": {str(p): e for p, e in sorted(fac.items())},
        "sigma_star_factorint": str(s),
        "ok": True,
    }
    if rec["d_divides_2m"] and rec["a_valid_for_upn"]:
        n = (2 ** rec["nearest_exponent_a"]) * m
        cert = upn.check(n)
        assert cert["ok"], f"n={n} from m={m} is not unitary perfect"
        out["n"] = str(n)
        out["upn_check_ok"] = True
    return out


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------


def run(
    m_max: int,
    segment_size: int,
    samples: int,
    seed: int,
    top_k: int,
    out: Path,
) -> dict:
    t_start = time.time()
    root = math.isqrt(m_max)
    primes = seg.odd_primes_upto(root)
    n_odd = (m_max + 1) // 2
    rng = np.random.default_rng(seed)

    counters = {
        "d_positive": 0,
        "d_zero": 0,
        "d_negative": 0,
        "divisible": 0,
        "div_pow2": 0,
        "div_one": 0,
        "hits": {},
    }
    collected: list[dict] = []
    checked = 0
    screened = 0
    sieve_seconds = 0.0
    analysis_seconds = 0.0
    n_seg = math.ceil(n_odd / segment_size)

    print(
        f"E12 near-miss: m_max={m_max}, segment={segment_size} odd numbers, "
        f"{len(primes)} odd primes <= isqrt(m_max)={root}, {n_seg} segments",
        flush=True,
    )

    for seg_i in range(n_seg):
        i0 = seg_i * segment_size
        i1 = min(i0 + segment_size, n_odd)
        lo = 2 * i0 + 1
        hi = 2 * i1 + 1  # exclusive

        t = time.time()
        sigma, residual = seg.sieve_segment(lo, hi, primes, m_max)
        sieve_seconds += time.time() - t

        checked += seg.verify_segment(lo, sigma, residual, root, samples, rng)

        t = time.time()
        s = seg.final_sigma(sigma, residual)
        del sigma, residual
        seg_best, n_exact = analyse_segment(lo, s, counters, top_k)
        collected.extend(seg_best)
        screened += n_exact
        analysis_seconds += time.time() - t
        del s

        print(
            f"[{time.time() - t_start:8.2f}s] segment {seg_i + 1}/{n_seg} "
            f"[m {lo}..{hi - 2}] exact-evaluated {screened}, "
            f"divisible {counters['divisible']}, "
            f"UPN odd parts {counters['div_pow2']}",
            flush=True,
        )

    # Exact ranking.  Fraction ordering is exact; m breaks ties.
    collected.sort(key=lambda r: (Fraction(r["relative_distance"]), r["m"]))
    top = collected[:top_k]

    # Independent verification of every reported near-miss (factorint path).
    verified = [verify_record(rec) for rec in top]
    extra = 0
    if len(collected) > top_k:
        sample_n = min(50, len(collected) - top_k)
        picks = rng.choice(len(collected) - top_k, size=sample_n, replace=False)
        for j in picks:
            verify_record(collected[top_k + int(j)])
            extra += 1

    # The known odd parts must be exact hits with the right exponent.
    hits = counters["hits"]
    for mm, aa in KNOWN_ODD_PARTS.items():
        assert hits.get(str(mm)) == aa, (
            f"known unitary perfect odd part {mm} missing or wrong: {hits}"
        )

    exact_hits = []
    for key, aa in sorted(hits.items(), key=lambda kv: int(kv[0])):
        mm = int(key)
        n = (2**aa) * mm
        cert = upn.check(n)
        exact_hits.append(
            {
                "m": mm,
                "a": aa,
                "n": str(n),
                "a_valid_for_upn": aa >= 1,
                "upn_check_ok": cert["ok"],
                "known": mm in KNOWN_ODD_PARTS,
            }
        )
    # m = 1 gives v = 1 = 2^0: a power-of-two hit, but a = 0 is not allowed.

    total_seconds = time.time() - t_start
    counts = {
        "odd_m_total_including_1": n_odd,
        "d_positive": counters["d_positive"],
        "d_zero": counters["d_zero"],
        "d_negative": counters["d_negative"],
        "divisible_d_divides_2m": counters["divisible"],
        "divisible_and_v_power_of_two_a_ge_1": counters["div_pow2"],
        "divisible_and_v_equals_1_a_0": counters["div_one"],
        "divisible_fail_only_power_of_two": (
            counters["divisible"] - counters["div_pow2"] - counters["div_one"]
        ),
    }

    report = {
        "experiment": "e12-near-miss",
        "description": (
            "Near-miss spectrum of v(m) = 2m/d(m) - 1 = sigma*(m)/d(m) against "
            "powers of two for all odd m <= m_max, d(m) = 2m - sigma*(m) > 0. "
            "Unitary perfection of 2^a*m is exactly v(m) = 2^a with a >= 1."
        ),
        "metric": {
            "u": "2m/d(m)",
            "v": "u - 1 = sigma*(m)/d(m)",
            "relative_distance": (
                "|v - 2^a| / 2^a with a = argmin_b |v - 2^b| / 2^b "
                "(exact rational; ties go to the smaller b)"
            ),
            "near_miss_restriction": (
                "a >= 1: a = 0 (v near 1) is not a valid unitary-perfect "
                "exponent and is attained trivially by every large prime"
            ),
            "selection": (
                f"per segment, entries with a >= 1 and float64 distance at "
                f"most the {max(1000, 4 * top_k)}-th smallest (1e-9 margin) "
                f"are re-evaluated exactly; the per-segment top-{top_k} are "
                f"kept and the global top-{top_k} is their exact sort"
            ),
        },
        "m_max": m_max,
        "segment_odd_numbers": segment_size,
        "segments": n_seg,
        "runtime": {
            "sieve_seconds": round(sieve_seconds, 1),
            "analysis_seconds": round(analysis_seconds, 1),
            "total_seconds": round(total_seconds, 1),
        },
        "sample_checks_sigma_vs_factorint": checked,
        "exact_evaluated_for_ranking": screened,
        "counts": counts,
        "exact_hits": exact_hits,
        "near_misses": top,
        "verification": {
            "reported_near_misses_verified": len(verified),
            "additional_random_near_misses_verified": extra,
            "all_ok": all(v["ok"] for v in verified),
            "details": verified,
        },
    }

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2))

    # ------------------------------------------------------------------
    # stdout summary
    # ------------------------------------------------------------------
    print()
    print(f"M = {m_max}  ({n_odd} odd m including 1)")
    print(
        f"runtime: sieve {sieve_seconds:.1f}s, analysis {analysis_seconds:.1f}s, "
        f"total {total_seconds:.1f}s; {checked} sigma* sample checks"
    )
    print(
        f"d > 0: {counts['d_positive']}   d = 0: {counts['d_zero']}   "
        f"d < 0: {counts['d_negative']}"
    )
    print(
        f"d | 2m: {counts['divisible_d_divides_2m']}   of which v = 2^a "
        f"(a >= 1): {counts['divisible_and_v_power_of_two_a_ge_1']}   "
        f"v = 1 (a = 0): {counts['divisible_and_v_equals_1_a_0']}   "
        f"fail only power-of-two: {counts['divisible_fail_only_power_of_two']}"
    )
    print("exact hits (m, a, n):")
    for h in exact_hits:
        print(f"  m={h['m']:<8} a={h['a']:<3} n={h['n']:<12} known={h['known']}")
    print(f"top {len(top)} near-misses (exact):")
    for i, rec in enumerate(top, 1):
        print(
            f"  {i:3d}. m={rec['m']:<12} d={rec['deficiency']:<12} "
            f"a={rec['nearest_exponent_a']:<3} v={rec['v']:<22} "
            f"rel={rec['relative_distance']:<24} "
            f"({rec['relative_distance_float']:.3e}) "
            f"d|2m={rec['d_divides_2m']}"
        )
    print(f"wrote {out}")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m-max", type=int, default=10**10)
    parser.add_argument(
        "--segment-size",
        type=int,
        default=32_000_000,
        help="odd numbers per sieve segment (32M -> 256 MB per int64 array)",
    )
    parser.add_argument(
        "--samples",
        type=int,
        default=50,
        help="random m per segment re-checked with factorint",
    )
    parser.add_argument("--seed", type=int, default=1052)
    parser.add_argument("--top-k", type=int, default=50)
    parser.add_argument(
        "--out",
        type=Path,
        default=(
            Path(__file__).resolve().parent / "reports" / "e12-near-miss.json"
        ),
    )
    args = parser.parse_args()
    run(
        m_max=args.m_max,
        segment_size=args.segment_size,
        samples=args.samples,
        seed=args.seed,
        top_k=args.top_k,
        out=args.out,
    )


if __name__ == "__main__":
    main()
