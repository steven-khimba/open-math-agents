#!/usr/bin/env python3
"""Exact R1 packet gain and disjointness checks for q=17 and q=53."""

from bisect import bisect_left
from fractions import Fraction
from functools import lru_cache
from math import isqrt

N = 10**6
ERROR = Fraction(1, 2**60)
DELTA = Fraction(1, 2**69) + Fraction(1, 2**139)
NORMALIZATION_CAP = (1 + DELTA) / (1 - DELTA)


def lane(q, charge, multiplier=1):
    numerator = multiplier * q**charge
    return Fraction(numerator, 1 << (numerator.bit_length() - 1))


def available_lanes(q, max_charge, multiplier):
    values = {}
    for charge in range(1, max_charge + 1):
        value = lane(q, charge, multiplier)
        assert value * NORMALIZATION_CAP < 2
        assert value > NORMALIZATION_CAP
        values[charge] = value
    return values


def least_factors(cutoff=N):
    table = list(range(cutoff + 2))
    for p in range(2, isqrt(cutoff + 1) + 1):
        if table[p] == p:
            for k in range(p * p, cutoff + 2, p):
                if table[k] == k:
                    table[k] = p
    return table


def packet_prefixes(q, max_charge, target, least):
    """Prefixes through the sieve cutoff that can reach the target band."""
    cutoff = len(least) - 2
    low, high = target - ERROR, target + ERROR
    primes, charges, children, parents = [], [], [], []
    index = {}
    for p in range(7, cutoff + 1, 2):
        if least[p] != p or p == q or p % 3 != 1 or p % 5 == 4:
            continue
        if Fraction(p + 1, p) >= high:
            continue
        odd = p + 1
        while odd % 2 == 0:
            odd //= 2
        charge = 0
        while odd % q == 0:
            odd //= q
            charge += 1
        if charge > max_charge:
            continue
        child_indices = []
        while odd > 1:
            r = least[odd]
            odd //= r
            if r not in index or child_indices and index[r] == child_indices[-1]:
                break
            child_indices.append(index[r])
        else:
            index[p] = len(primes)
            for c in child_indices:
                parents[c].append(len(primes))
            primes.append(p)
            charges.append(charge)
            children.append(frozenset(child_indices))
            parents.append([])

    exponent = 3
    while 2**exponent - 1 <= cutoff:
        exponent += 2
    mersenne_mass = Fraction(8, 3 * (2**exponent - 2))

    scale = 1 << 96

    def upper_scaled(value):
        return (value.numerator * scale + value.denominator - 1) // value.denominator

    def upper_product(x, y):
        return (x * y + scale - 1) // scale

    @lru_cache(maxsize=None)
    def chain(p):
        return upper_scaled(Fraction(p + 1, p - 1))

    count = len(primes)
    start_cap = [None] * (count + 1)
    start_cap[count] = [upper_scaled(Fraction(cutoff + 2, cutoff)**j / (1 - mersenne_mass))
                        for j in range(max_charge + 1)]
    for k in range(count - 1, -1, -1):
        start_cap[k] = start_cap[k + 1].copy()
        charge = charges[k]
        if not children[k]:
            for j in range(charge, max_charge + 1):
                with_leaf = upper_product(chain(primes[k]), start_cap[k + 1][j - charge])
                start_cap[k][j] = max(start_cap[k][j], with_leaf)

    @lru_cache(maxsize=None)
    def continuation(c, k):
        i = bisect_left(parents[c], k)
        return chain(primes[parents[c][i]]) if i < len(parents[c]) else chain(cutoff + 1)

    visited, survivors = 0, []

    def visit(i, free, gain, prefix, budget):
        nonlocal visited
        visited += 1
        if gain >= high:
            return
        left = gain.numerator * low.denominator
        right = gain.denominator * low.numerator * scale
        for k in range(i, count + 1):
            cap = start_cap[k][budget]
            for c in free:
                cap = upper_product(cap, continuation(c, k))
            if left * cap < right:
                return
            if k == count:
                survivors.append(frozenset(prefix))
                return
            if charges[k] <= budget and children[k] <= free:
                p = primes[k]
                visit(k + 1, (free - children[k]) | {k}, gain * Fraction(p + 1, p),
                      (*prefix, p), budget - charges[k])

    visit(0, frozenset(), Fraction(1), (), max_charge)
    print(f"q={q}, charge={max_charge}, target={target}: "
          f"{count} candidates, {visited} prefixes, {len(survivors)} survive.")
    return survivors


def check_three_packets(q, threshold):
    ceiling = Fraction(65, 64)
    role_lanes = [available_lanes(q, threshold, multiplier) for multiplier in (5, 1, 13)]
    strip, untouched, mixed = [{j: r for j, r in values.items() if r <= ceiling * NORMALIZATION_CAP}
                              for values in role_lanes]
    feasible = [(u, v, j) for u, ru in strip.items() for v, rv in untouched.items()
                for j, rj in mixed.items() if u + v + j <= threshold
                and ru * rv * rj <= ceiling * NORMALIZATION_CAP**3]
    assert feasible and min(map(sum, feasible)) == threshold
    print(f"q={q}: three packets spend at least {threshold}, first lanes {feasible[0]}.")


def inclusion_minimal(prefixes):
    """Keep enough prefixes to answer every disjointness query."""
    minimal, root = [], {}

    def contains_kept(node, ordered, start):
        if None in node:
            return True
        for i in range(start, len(ordered)):
            child = node.get(ordered[i])
            if child is not None and contains_kept(child, ordered, i + 1):
                return True
        return False

    ordered_prefixes = sorted({tuple(sorted(row)) for row in prefixes}, key=lambda row: (len(row), row))
    for row in ordered_prefixes:
        if contains_kept(root, row, 0):
            continue
        minimal.append(frozenset(row))
        node = root
        for prime in row:
            node = node.setdefault(prime, {})
        node[None] = {}
    return minimal


def find_disjoint_triple(first, second, third):
    """Return one disjoint union, or None if every triple intersects."""
    indexed, left, right = sorted((first, second, third), key=len, reverse=True)
    if not right:
        return None
    hits = {}
    for i, prefix in enumerate(indexed):
        for prime in prefix:
            hits[prime] = hits.get(prime, 0) | (1 << i)
    all_hits = (1 << len(indexed)) - 1
    for a in left:
        for b in right:
            if a.isdisjoint(b):
                blocked = 0
                for prime in a | b:
                    blocked |= hits.get(prime, 0)
                available = all_hits ^ blocked
                if available:
                    index = (available & -available).bit_length() - 1
                    return a | b | indexed[index]
    return None


def has_disjoint_triple(first, second, third):
    return find_disjoint_triple(first, second, third) is not None


def check_two_packets(q, results, least):
    """Exhaust the two packets of the first factor and the residual seed quotient."""

    @lru_cache(maxsize=None)
    def prefixes(multiplier, charge):
        return inclusion_minimal(packet_prefixes(q, charge, lane(q, charge, multiplier), least))

    for w, expected in results:
        total_lane = lane(q, w) * Fraction(5, 8)
        assert Fraction(1) < total_lane < Fraction(5, 4) / NORMALIZATION_CAP
        strip, untouched = (available_lanes(q, w, c) for c in (5, 1))
        pairs = [(u, v) for u, ru in strip.items() for v, rv in untouched.items()
                 if not (q == 53 and u == 1 or q == 17 and v == 1) and u + v <= w
                 and ru * rv <= total_lane * NORMALIZATION_CAP**2]
        if (q, w) == (53, 23):
            assert pairs == [(12, 11)]
            divided, undivided = prefixes(5, 12), prefixes(1, 11)
            assert divided and undivided
            assert all(211 in prefix for prefix in divided + undivided)

        assert all(pair in pairs and sum(pair) == w for pair in expected)
        for u, v in pairs:
            if (u, v) in expected:
                continue
            remaining = w - u - v
            residual = prefixes(1, remaining) if remaining else [frozenset()]
            undivided = prefixes(1, v)
            divided = prefixes(5, u) if undivided and residual else []
            disjoint = has_disjoint_triple(divided, undivided, residual)
            assert not disjoint, (q, w, u, v)
        print(f"q={q}: w={w}, {len(pairs)} initial charge pairs, allowed pairs within {expected}.")



def main():
    least = least_factors()
    assert 2 * (NORMALIZATION_CAP - 1) < ERROR
    assert pow(2, 4, 17) == 16
    assert pow(2, 26, 53) == 52 and pow(2, 4, 53) != 1
    assert Fraction(65, 64) * NORMALIZATION_CAP < Fraction(5, 4)
    assert not packet_prefixes(17, 1, lane(17, 1), least)
    assert not packet_prefixes(53, 1, lane(53, 1, 5), least)
    assert all(lane(53, j) <= Fraction(8, 5) for j in (24, 25))
    check_two_packets(17, [(21, []), (22, [(8, 14), (10, 12)]),
                           (31, [(8, 23)]), (32, [])], least)
    check_two_packets(53, [(23, []), (26, [(15, 11)]), (30, []), (34, []),
                           (37, [(26, 11)]), (41, []), (45, []), (48, [(12, 36)]),
                           (52, []), (56, [])], least)
    check_three_packets(17, 343)
    check_three_packets(53, 125)


if __name__ == "__main__":
    main()
