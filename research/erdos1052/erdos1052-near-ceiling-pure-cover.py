#!/usr/bin/env python3
"""Exact finite cover for the normalised abundance of arbitrary pure forests."""

from fractions import Fraction
from itertools import combinations
from math import gcd, prod


MODULUS = 15015
PERIOD = 60
REFINED_PRIMES = (3, 5, 7, 11, 13, 17, 31, 41, 61, 151, 241)
REFINED_PERIOD = 120
DEPTH = 14
CUTOFF = 12
SCALE = 2 ** (DEPTH + CUTOFF + 4)
TAIL = (8 * SCALE + 3 * 2 ** (CUTOFF + 2) - 1) // (3 * 2 ** (CUTOFF + 2))
MINIMUM_INDEX = 17


def merge(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if result and lo <= result[-1][1]:
            if hi > result[-1][1]:
                result[-1] = (result[-1][0], hi)
        else:
            result.append((lo, hi))
    return result


def add_intervals(lhs, rhs):
    return merge((lo + left, hi + right) for lo, hi in lhs for left, right in rhs)


def unary_cover(exponent_residue, modulus):
    start = (pow(2, exponent_residue, modulus) - 1) % modulus
    states = [(start, 0)]
    for _ in range(DEPTH):
        new = []
        for state, word in states:
            doubled = 2 * state % modulus
            new.append((doubled, 2 * word))
            lowered = (doubled - 1) % modulus
            if gcd(lowered, modulus) == 1:
                new.append((lowered, 2 * word + 1))
        states = new
    return merge((2**DEPTH + word, 2**DEPTH + word + 1) for _, word in states)


def normalised_cover(modulus, period):
    assert pow(2, period, modulus) == 1
    classes = [k for k in range(period) if gcd(k, period) == 1]
    core = {k: unary_cover(k, modulus) for k in classes}
    intervals = []
    for k in classes:
        offsets = [d for d in range(2, CUTOFF + 1, 2) if (k + d) % period in core]
        for slots in range(len(offsets) + 1):
            for subset in combinations(offsets, slots):
                current = [(l * (SCALE // 2**DEPTH), u * (SCALE // 2**DEPTH))
                           for l, u in core[k]]
                for d in subset:
                    coef = SCALE // 2 ** (DEPTH + d)
                    current = add_intervals(
                        current, [(l * coef, u * coef) for l, u in core[(k + d) % period]]
                    )
                intervals.extend((l, u + TAIL) for l, u in current)
    return merge(intervals)


def main():
    intervals = normalised_cover(MODULUS, PERIOD)
    assert len(intervals) == 64
    assert intervals[-1][1] == 2466748091
    analytic_error = Fraction(5, 2**MINIMUM_INDEX)
    pure_error_upper = Fraction(intervals[-1][1], SCALE) + analytic_error
    assert pure_error_upper < Fraction(23, 10)
    assert pure_error_upper * Fraction(1000, 999) < Fraction(23, 10)

    expected_gaps = (
        (1291812971, 1342177280),
        (1427978203, 1476395008),
        (1771757419, 1879048192),
        (2233046715, 2281701376),
        (2357761723, 2415919104),
    )
    actual_gaps = {(lower_gap, upper_gap)
                   for (_, lower_gap), (upper_gap, _) in zip(intervals, intervals[1:])}
    assert set(expected_gaps) <= actual_gaps

    rounded_windows = ((121, 124), (134, 137), (166, 174), (209, 212), (220, 224))
    erasure = Fraction(1, 1000)
    for (left, right), (low, high) in zip(expected_gaps, rounded_windows):
        assert Fraction(left, SCALE) + analytic_error < (1 - erasure) * Fraction(low, 100)
        assert Fraction(high, 100) < Fraction(right, SCALE)
        print(f"Excludes [{low}/100,{high}/100] under erasure <= 1/1000")
    assert pow(2, 24, 241) == 1
    assert {k % 24 for k in range(41, 120, 60)} == {5, 17}
    assert pow(2, 5 + 3, 241) == 15
    assert pow(2, 17 + 6, 241) == 121

    refined = normalised_cover(prod(REFINED_PRIMES), REFINED_PERIOD)
    assert len(refined) == 152
    assert refined[-1][1] == 2441924571
    refined_upper = Fraction(refined[-1][1], SCALE) + analytic_error
    assert refined_upper < Fraction(2275, 1000)
    assert refined_upper < (1 - erasure) * Fraction(2277, 1000)
    print(f"Refined {len(refined)} intervals, upper endpoint {refined[-1][1]}/{SCALE}")
    print("Excludes z >= 2277/1000 under erasure <= 1/1000")
    print(f"{len(intervals)} intervals with denominator {SCALE}")
    print(f"Maximum upper endpoint {intervals[-1][1]}/{SCALE}")


if __name__ == "__main__":
    main()
