#!/usr/bin/env python3
"""Exact finite checks for the two-square clean-slot density theorem.

A slot x is clean when no nonsquare powerful q lies strictly between
(x-2)^2 and x^2-2.  Every nonsquare powerful q has the unique form
a^2 b^3 with squarefree b >= 2.
"""

from __future__ import annotations

import argparse
import math


def cube_root_floor(n: int) -> int:
    lo, hi = 0, 1
    while hi**3 <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def squarefree_sieve(limit: int) -> bytearray:
    squarefree = bytearray(b"\x01") * (limit + 1)
    squarefree[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        p2 = p * p
        squarefree[p2 : limit + 1 : p2] = b"\x00" * (
            (limit - p2) // p2 + 1
        )
    return squarefree


def clean_slots(limit: int) -> tuple[int, int, int]:
    """Return clean count, total tested, and exact (a,b) rows considered."""
    bad = bytearray(limit + 1)
    bmax = cube_root_floor(limit * limit - 1)
    squarefree = squarefree_sieve(bmax)
    rows = 0
    for b in range(2, bmax + 1):
        if not squarefree[b]:
            continue
        b3 = b**3
        amax = math.isqrt((limit * limit - 1) // b3)
        for a in range(1, amax + 1):
            rows += 1
            q = a * a * b3
            floor_root = math.isqrt(q)
            # b is squarefree and b >= 2, so q is not a square.  Only the
            # next two integers can have q in their width-two square slot.
            for x in (floor_root + 1, floor_root + 2):
                if 3 <= x <= limit and (x - 2) ** 2 < q < x * x - 2:
                    bad[x] = 1
    total = max(0, limit - 2)
    return total - sum(bad[3:]), total, rows


def product_bounds(cutoff: int, digits: int = 24) -> tuple[int, int, int, int]:
    """Certified fixed-point bounds for the infinite Euler product.

    Every operation is integer arithmetic with outward rounding.  The tail
    uses sum_{n>B} n^-3/2 <= 2/sqrt(B), without a squarefree assumption.
    Returns lower numerator, upper numerator, common power-of-ten scale, and
    the number of included squarefree terms.
    """
    squarefree = squarefree_sieve(cutoff)
    scale = 10**digits
    scale2 = scale * scale
    lower = upper = scale
    terms = 0
    for b in range(2, cutoff + 1):
        if squarefree[b]:
            sqrt_floor = math.isqrt(b * scale2)
            # sqrt_floor/scale <= sqrt(b) < (sqrt_floor+1)/scale.
            # Therefore these are outward bounds for c=2/b^(3/2).
            c_upper_den = b * sqrt_floor
            c_lower_den = b * (sqrt_floor + 1)
            factor_lower_num = c_upper_den - 2 * scale
            factor_upper_num = c_lower_den - 2 * scale
            lower = lower * factor_lower_num // c_upper_den
            upper = (
                upper * factor_upper_num + c_lower_den - 1
            ) // c_lower_den
            terms += 1

    # Product(1-c_i) >= 1-sum(c_i).  The omitted c_i sum is at most
    # 2 * integral_B^infinity u^-3/2 du = 4/sqrt(B).  Use an upper
    # fixed-point bound for 4/sqrt(B), then round the product downward.
    cutoff_sqrt_floor = math.isqrt(cutoff * scale2)
    tail_upper_num = (4 * scale2 + cutoff_sqrt_floor - 1) // cutoff_sqrt_floor
    tail_factor_num = max(0, scale - tail_upper_num)
    lower = lower * tail_factor_num // scale
    return lower, upper, scale, terms


def fixed_decimal(
    numerator: int, scale: int, places: int = 12, *, round_up: bool = False
) -> str:
    unit = scale // (10**places)
    displayed_units, remainder = divmod(numerator, unit)
    if round_up and remainder:
        displayed_units += 1
    decimal_scale = 10**places
    return (
        f"{displayed_units // decimal_scale}."
        f"{displayed_units % decimal_scale:0{places}d}"
    )


def brute_powerful(n: int) -> bool:
    if n < 1:
        return False
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent == 1:
            return False
        p += 1
    return n == 1


def independent_small_check(limit: int) -> None:
    clean, total, _ = clean_slots(limit)
    brute_clean = 0
    for x in range(3, limit + 1):
        has_intruder = any(
            brute_powerful(q) and math.isqrt(q) ** 2 != q
            for q in range((x - 2) ** 2 + 1, x * x - 2)
        )
        brute_clean += not has_intruder
    assert clean == brute_clean, (clean, brute_clean, total)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1_000_000)
    parser.add_argument("--product-cutoff", type=int, default=1_000_000)
    parser.add_argument("--brute-limit", type=int, default=400)
    args = parser.parse_args()

    independent_small_check(args.brute_limit)
    clean, total, rows = clean_slots(args.limit)
    lower, upper, scale, terms = product_bounds(args.product_cutoff)
    print(f"independent small check: PASS through x={args.brute_limit}")
    print(f"finite range: x=3..{args.limit}")
    print(f"exact (a,b) rows: {rows}")
    print(f"clean slots: {clean}/{total} = {clean / total:.12f}")
    print(f"Euler product terms through {args.product_cutoff}: {terms}")
    print(
        "density certified interval: "
        f"[{fixed_decimal(lower, scale)}, "
        f"{fixed_decimal(upper, scale, round_up=True)}]"
    )


if __name__ == "__main__":
    main()
