#!/usr/bin/env python3
"""Exact prefix exclusion for v2(a)=1 and 3 dividing a/2."""

from bisect import bisect_left
from fractions import Fraction
from functools import lru_cache
from math import isqrt

CUTOFF = 1_000_000
TARGET = Fraction(65, 64)
LOWER = TARGET - Fraction(1, 2**60)
EXPECTED = {11: (22, 3), 19: (35, 13), 23: (23, 4), 41: (25, 5)}


def least_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] == p:
            for multiple in range(p*p, limit + 1, p):
                if factors[multiple] == multiple:
                    factors[multiple] = p
    return factors


def candidates(q, factors):
    values, children, parents = [], [], []
    index = {}
    for p in range(67, CUTOFF + 1, 2):
        if factors[p] != p or p == q or p % 3 != 1 or p % 5 == 4:
            continue
        n = p + 1
        while n % 2 == 0:
            n //= 2
        while n % q == 0:
            n //= q
        child_indices = []
        while n > 1:
            child = factors[n]
            n //= child
            if child not in index or (child_indices and index[child] == child_indices[-1]):
                break
            child_indices.append(index[child])
        else:
            k = len(values)
            index[p] = k
            for child in child_indices:
                parents[child].append(k)
            values.append(p)
            children.append(frozenset(child_indices))
            parents.append([])
    return values, children, parents


def high_leaf_reciprocal_bound(q):
    """Sum upper bounds on all paths from roots above CUTOFF."""
    exponent = (CUTOFF + 1).bit_length() - 1
    if exponent % 2 == 0:
        exponent += 1
    if (1 << exponent) - 1 <= CUTOFF:
        exponent += 2
    first_large_j = 1
    while 2 * q**first_large_j <= CUTOFF + 1:
        first_large_j += 1
    mersenne_sum = Fraction(8, 3 * ((1 << exponent) - 2))
    charged_sum = Fraction(4 * (first_large_j - 1) + 5, CUTOFF - 1)
    return mersenne_sum + charged_sum


def check_q(q, factors):
    values, children, parents = candidates(q, factors)
    count = len(values)

    @lru_cache(maxsize=None)
    def chain_cap(p):
        return Fraction(p + 1, p - 1)

    root_tails = [Fraction(1)] * (count + 1)
    root_tails[count] = 1 / (1 - high_leaf_reciprocal_bound(q))
    for k in range(count - 1, -1, -1):
        root_tails[k] = root_tails[k + 1]
        if not children[k]:
            root_tails[k] *= chain_cap(values[k])

    @lru_cache(maxsize=None)
    def continuation(child, k):
        i = bisect_left(parents[child], k)
        first = values[parents[child][i]] if i < len(parents[child]) else CUTOFF + 1
        return chain_cap(first)

    nodes = 0
    survivors = 0

    def visit(i, open_children, gain):
        nonlocal nodes, survivors
        nodes += 1
        if gain >= TARGET:
            return
        for k in range(i, count + 1):
            cap = gain * root_tails[k]
            for child in open_children:
                cap *= continuation(child, k)
            if cap < LOWER:
                return
            if k == count:
                survivors += 1
                return
            if children[k] <= open_children:
                p = values[k]
                visit(k + 1, (open_children - children[k]) | {k}, gain * Fraction(p + 1, p))

    visit(0, frozenset(), Fraction(1))
    assert (count, nodes) == EXPECTED[q]
    assert survivors == 0
    print(f"q={q}: {count} candidates, {nodes} prefixes, no surviving cut.")


def main():
    assert Fraction(128, 65) * TARGET == 2
    assert 4**3 + 1 == 5 * 13
    assert (5 + 1) % 3 == 0 and (13 + 1) % 7 == 0
    assert Fraction(62, 61) > TARGET
    assert TARGET / ((1 + Fraction(1, 2**64)) * (1 + Fraction(1, 11**64))) > LOWER
    factors = least_factors(CUTOFF + 1)
    for q in EXPECTED:
        check_q(q, factors)


if __name__ == "__main__":
    main()
