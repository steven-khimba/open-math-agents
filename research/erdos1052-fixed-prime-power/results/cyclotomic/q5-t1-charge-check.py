#!/usr/bin/env python3
"""Replay the q=5 Aurifeuillean seed restrictions and charge table."""

from fractions import Fraction as Q
from math import isqrt

DELTA = Q(1, 2**9) + Q(1, 2**19)
NORMALIZATION = (1 + DELTA) / (1 - DELTA)
TABLE = {11: (16, 19), 23: (10, 13), 29: (10, 13), 47: (7, 10), 59: (7, 10)}


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def lane(j):
    p = 5**j
    return Q(p, 1 << (p.bit_length() - 1))


def main():
    for residue in (1, 3, 5, 7):
        factors = [2**residue + 1 + sign * 2**((residue + 1) // 2) for sign in (-1, 1)]
        reduced = [value // 5 if value % 5 == 0 else value for value in factors]
        expected = 1 if residue in (1, 3) else 2
        assert [value % 3 for value in reduced] == [expected, expected]
    for exponent, chain in ((3, (13,)), (11, (2113, 7)), (17, (26317, 13159, 7))):
        assert pow(4, exponent, chain[0]) == chain[0] - 1
        assert all(prime(p) for p in chain)
        assert all((parent + 1) % child == 0 for parent, child in zip(chain, chain[1:]))
    assert (5**2 + 1) % 13 == 0 and (13 + 1) % 7 == 0

    assert Q(5, 4) * NORMALIZATION < Q(4, 3)
    assert Q(2) / NORMALIZATION > Q(13, 8)
    assert NORMALIZATION < Q(4, 3)
    for j in range(1, 20):
        assert lane(j) * NORMALIZATION / 2 < 1
        assert 2 * lane(j) / NORMALIZATION > 2

    for s, expected in TABLE.items():
        assert prime(s) and (s + 1) % 3 == 0
        ceiling = Q(39*s, 32*(s + 1))
        assert Q(5, 4) / NORMALIZATION > ceiling
        allowed = [j for j in range(1, 20) if lane(j) / NORMALIZATION <= ceiling]
        assert tuple(allowed[:2]) == expected
        j, second = expected
        assert (lane(j) / NORMALIZATION)**2 > ceiling
        assert j + second == {11: 35, 23: 23, 29: 23, 47: 17, 59: 17}[s]
    print("Checked q=5 seed collisions, residue classes and the five adjusted-charge bounds.")


if __name__ == "__main__":
    main()
