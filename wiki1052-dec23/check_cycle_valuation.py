#!/usr/bin/env python3
"""Finite sanity checks for the exact valuation lemma (not a proof)."""

from sympy import factorint, primerange


def valuation(n: int, p: int) -> int:
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


count = 0
for b in primerange(7, 80):
    for e in range(2, 13):
        value = b**e + 1
        for q in factorint(value):
            k = value // q
            if q % 2 == 0 or k % 2:
                continue
            f = valuation(q + 1, b)
            if not f:
                continue
            B = b**f
            d = (k + 1) // B
            h = (q + 1) // B
            assert (k + 1) % B == 0
            assert valuation(k + 1, b) == f
            assert e >= 3 * f + 1, (b, e, f, q, k)
            assert b ** (e - 2 * f) == d * h - (d + h) // B
            if e < 4 * f:
                assert (k + 1) ** 2 * 2 > B**3
            count += 1

print(f"checked {count} positive-f supplier tuples")

binary_count = 0
for a in range(10, 81):
    value = 2**a + 1
    for q in factorint(value):
        if q < 67:
            continue
        k = value // q
        if k % 2 == 0:
            continue
        t = valuation(q + 1, 2)
        if valuation(k + 1, 2) != t:
            continue
        B = 2**t
        assert a >= 3 * t + 1, (a, t, q, k)
        if a < 4 * t:
            assert (k + 1) ** 2 * 2 > B**3
        binary_count += 1

print(f"checked {binary_count} binary supplier tuples")
