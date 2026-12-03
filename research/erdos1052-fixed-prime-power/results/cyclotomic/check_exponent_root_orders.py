#!/usr/bin/env python3
"""Verify the finite order tests for childless generalized Fermat roots."""

from math import gcd


EXPECTED = {
    11: [(3, 17)],
    17: [(1, 5), (4, 257), (13, 65537)],
    19: [(2, 17)],
    23: [(1, 5), (3, 17), (5, 257)],
    41: [(3, 17), (7, 257)],
    53: [(1, 5), (2, 17)],
    257: [(1, 5), (2, 17), (5, 65537)],
}


def v2(n):
    return (n & -n).bit_length() - 1


def replay(q):
    c = v2(q * q - 1)
    exceptions = []
    for s in range(1, (1 << c) - 1):
        order_height = s + 1 if s <= c else c
        modulus = (1 << (1 << order_height)) - 1
        divisor = gcd(pow(q, 1 << s, modulus) + 1, modulus)
        if divisor > 1:
            assert divisor % 3 == 2
            exceptions.append((s, divisor))
    return c, exceptions


if __name__ == "__main__":
    for q, expected in EXPECTED.items():
        c, exceptions = replay(q)
        assert exceptions == expected
        print(f"q={q} c={c} checked through s={(1 << c) - 2}: {exceptions}")
