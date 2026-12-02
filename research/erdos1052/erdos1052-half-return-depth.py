#!/usr/bin/env python3
"""Replay the affine-path identities and the depth inequality on exact rows."""

from fractions import Fraction
from math import isqrt, prod


def check_path(prime, exponent, path, returned):
    for base in (prime, *path):
        assert base > 2 and all(base % d for d in range(2, isqrt(base) + 1))

    root, site = path[0], path[-1]
    source = prime**exponent + 1
    assert source % root == 0
    q = source // root
    y = prime**returned
    x = prime**(exponent - returned)
    assert (site + 1) % y == 0
    unit = (site + 1) // y
    assert unit % 2 == 0 and unit % prime != 0

    upward_multipliers = []
    for parent, child in zip(path, path[1:]):
        assert (parent + 1) % child == 0
        multiplier = (parent + 1) // child
        assert multiplier % 2 == 0
        upward_multipliers.append(multiplier)
    upward_multipliers.reverse()
    m = prod(upward_multipliers)
    v = m * site - root
    assert 0 <= v < m

    b, remainder = divmod(1 + q * (m + v), y)
    assert b > 0 and remainder == 0
    assert x + b == q * m * unit
    r = Fraction(m + v, m)
    s = exponent - 2 * returned
    assert s >= 0
    if s == 0:
        assert exponent == 2 and returned == 1
        assert q == 2 and unit == 2 and b == 1
        assert all(multiplier == 2 for multiplier in upward_multipliers)
        assert prime + 1 == 2**(len(upward_multipliers) + 2)

    theta = Fraction(unit * b, prime**s)
    epsilon = theta - r
    assert epsilon == Fraction(unit + theta * b, x + b) > 0
    assert epsilon < Fraction(15, y)
    ancestor_return = 0
    stripped_product = m
    while stripped_product % prime == 0:
        ancestor_return += 1
        stripped_product //= prime
    gap = s - ancestor_return
    denominator = theta.denominator
    assert gap >= 0 and denominator == prime**gap
    if gap == 0:
        assert b == prime**s and unit == 2 and (prime**s + 1) % q == 0
        if exponent & (exponent - 1) == 0:
            assert q == 2 and (y + 1) % 4 == 0
    assert m >= 1 / (denominator * epsilon)

    partial = 1
    truncated = Fraction(1)
    for multiplier in upward_multipliers:
        assert theta - truncated >= Fraction(1, denominator * partial)
        assert 0 < r - truncated < Fraction(2, multiplier * partial)
        if partial <= 1 / (2 * denominator * epsilon):
            assert multiplier < 4 * denominator
        partial *= multiplier
        truncated += Fraction(1, partial)
    assert partial == m and truncated == r
    assert Fraction(prime**returned, prime**s) < 30 * (4 * prime**s)**len(upward_multipliers)

    assert Fraction(prime**returned, prime**gap) < 30 * (4 * prime**gap)**len(upward_multipliers)

    print(f"{prime}^{exponent}, path {path}: return {returned}, ancestor return {ancestor_return}")


if __name__ == "__main__":
    check_path(3, 2, (5,), 1)
    check_path(3, 8, (17,), 2)
    check_path(5, 4, (313, 157, 79), 1)
    check_path(7, 4, (1201, 601), 1)
    check_path(7, 8, (169553,), 1)
    check_path(7, 32, (7699649, 7333, 193, 97), 2)
