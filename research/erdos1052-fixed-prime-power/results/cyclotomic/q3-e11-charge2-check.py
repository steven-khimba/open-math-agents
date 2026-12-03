#!/usr/bin/env python3
"""Certify that a charge-2 packet outside the 3^11 core contains 47."""

from fractions import Fraction
from math import isqrt

CUTOFF = 20_000
CORE = {7, 17, 67, 83, 331, 661}
Q_CHARGE = 2
X_MIN = 2**64
LOWER = Fraction(9, 8) * Fraction(X_MIN, X_MIN + 1)
UPPER = Fraction(9, 8) * Fraction(X_MIN + 1, X_MIN)


def least_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if factors[multiple] == multiple:
                    factors[multiple] = p
    return factors


def candidates(core, cutoff=CUTOFF, budget=Q_CHARGE, charge_cost=int):
    factors = least_factors(cutoff + 1)
    primes, child_masks, charges = [], [], []
    index = {}
    for p in range(5, cutoff + 1, 2):
        if factors[p] != p or p in core:
            continue
        n = p + 1
        while n % 2 == 0:
            n //= 2
        charge = 0
        while n % 3 == 0:
            n //= 3
            charge += 1
        charge = charge_cost(charge)
        if charge > budget:
            continue
        mask = 0
        while n > 1:
            child = factors[n]
            n //= child
            if child not in index:
                break
            bit = 1 << index[child]
            if mask & bit:
                break
            mask |= bit
        else:
            index[p] = len(primes)
            primes.append(p)
            child_masks.append(mask)
            charges.append(charge)
    return primes, child_masks, charges


def large_mersenne_cap(first):
    exponent = max(3, first.bit_length() - 1)
    if exponent % 2 == 0:
        exponent += 1
    if (1 << exponent) - 1 < first:
        exponent += 2
    reciprocal_sum = Fraction(8, 3 * ((1 << exponent) - 2))
    return 1 / (1 - reciprocal_sum)


def enumerate_prefixes(core, cutoff=CUTOFF, lower=LOWER, upper=UPPER,
                       budget=Q_CHARGE, charge_cost=int):
    primes, child_masks, charges = candidates(core, cutoff, budget, charge_cost)
    thresholds = primes + [cutoff + 1]
    path_caps = [1 + Fraction(2, p - 1) for p in thresholds]
    mersenne_caps = [large_mersenne_cap(p) for p in thresholds]
    visits = 0
    surviving = []

    def visit(start, frontier, gain, charge, members):
        nonlocal visits
        visits += 1
        if gain > upper:
            return
        open_paths = bin(frontier).count("1") + budget - charge
        for k in range(start, len(thresholds)):
            cap = gain * path_caps[k] ** open_paths * mersenne_caps[k]
            if cap < lower:
                return
            if k == len(primes):
                surviving.append(members)
                return
            children = child_masks[k]
            new_charge = charge + charges[k]
            if children & frontier == children and new_charge <= budget:
                p = primes[k]
                visit(
                    k + 1,
                    (frontier ^ children) | (1 << k),
                    gain * Fraction(p + 1, p),
                    new_charge,
                    members | {p},
                )

    visit(0, 0, Fraction(1), 0, frozenset())
    return visits, surviving


def run():
    visits, surviving = enumerate_prefixes(CORE)
    assert (visits, len(surviving)) == (109, 16)
    first = {11, 47, 127, 751}
    second = {23, 31, 47, 61, 367}
    assert sum(first <= members for members in surviving) == 5
    assert sum(second <= members for members in surviving) == 11
    assert all(47 in members and (first <= members or second <= members)
               for members in surviving)
    print("Checked 109 prefixes and 16 surviving cuts; all contain 47.")


if __name__ == "__main__":
    run()
