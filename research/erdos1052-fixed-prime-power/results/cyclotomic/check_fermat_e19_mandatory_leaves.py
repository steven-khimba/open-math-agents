"""Exact gain caps for arbitrary leaf counts in the pure 3^19 Fermat packet."""

from fractions import Fraction
from functools import lru_cache
from math import prod

CORE = frozenset((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917))
CHARGE = 14
CUTOFF = 10**14
LANE = Fraction(4782969, 4194304)
TARGET = LANE - Fraction(1, 2**40)
NEUTRAL_CAPS = {
    1: Fraction(2),
    2: Fraction(13, 8),
    3: Fraction(5, 4),
    4: Fraction(29, 16),
}
UNARY_MULTIPLIERS = (2, 4, 6, 8, 12, 16, 18, 24, 32)


@lru_cache(maxsize=None)
def survives_compositeness_tests(p):
    """False certifies composite. An extra probable prime only enlarges the cap."""
    if p < 3 or p % 2 == 0:
        return p == 2
    if p > 5 and (p % 3 == 0 or p % 5 == 0):
        return False
    odd_part = p - 1
    valuation = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        valuation += 1
    for base in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if base % p == 0:
            continue
        residue = pow(base, odd_part, p)
        if residue in (1, p - 1):
            continue
        for _ in range(valuation - 1):
            residue = residue * residue % p
            if residue == p - 1:
                break
        else:
            return False
    return True


@lru_cache(maxsize=None)
def path_cap(p, depth):
    coefficient = Fraction(3, 2) if p % 3 == 2 else NEUTRAL_CAPS[p % 5]
    cap = 1 + coefficient / (p - 1)
    if depth == 0:
        return cap

    # A mixed parent has an ordinary sibling of size at least 17.
    # This alternative also covers every omitted larger unary multiplier.
    parents = [1 + Fraction(2, 34 * p - 2)]
    for multiplier in UNARY_MULTIPLIERS:
        parent = multiplier * p - 1
        if parent not in CORE and survives_compositeness_tests(parent):
            parents.append(path_cap(parent, depth - 1))
    return min(cap, Fraction(p + 1, p) * max(parents))


def bounded_leaves():
    for charge in range(CHARGE):
        for exponent in range(1, CUTOFF.bit_length() + 1):
            p = 2**exponent * 3**charge - 1
            if p > CUTOFF:
                break
            if p > 3 and p not in CORE and survives_compositeness_tests(p):
                yield p, charge


def gain_cap(excluded, depth):
    neutral = []
    best = [Fraction(1)] * CHARGE
    for p, charge in bounded_leaves():
        if p in excluded:
            continue
        cap = path_cap(p, depth)
        if charge == 0:
            neutral.append(cap)
            continue
        # A downward update spends the candidate leaf at most once.
        for budget in range(CHARGE - 1, charge - 1, -1):
            best[budget] = max(best[budget], best[budget - charge] * cap)

    high_path_sum = Fraction(2 * CHARGE + 4, CUTOFF - 1)
    return prod(neutral) * best[-1] / (1 - high_path_sum)


assert gain_cap({17}, 0) < Fraction(113, 100) < TARGET
assert gain_cap({47, 53}, 2) < Fraction(114, 100) < TARGET
print("Without leaf 17: gain below 1.13")
print("Without both leaves 47 and 53: gain below 1.14")

small = sorted((p, charge) for p, charge in bounded_leaves() if p <= 53)
assert small == [(17, 2), (47, 1), (53, 3)]

# The original Fermat terminal that spends one charge is not a leaf:
# its v_2(p+1) is 1, so a charged leaf there would be at most 2*3^14-1.
# Removing later paths therefore leaves at most this much charged-leaf gain.
def bound_next_leaf(prefix):
    prefix_cap = prod(path_cap(p, 6) for p, _ in prefix)
    remainder = CHARGE - 1 - sum(charge for _, charge in prefix)
    later_log_gain = Fraction(3, 2) * remainder + Fraction(77, 30)
    upper = 1 + LANE * later_log_gain / (TARGET - prefix_cap)
    assert prefix_cap < TARGET
    return upper.numerator // upper.denominator + 1


for leaf, charge, expected in ((47, 1, 576), (53, 3, 483)):
    prefix = ((17, 2), (leaf, charge))
    assert bound_next_leaf(prefix) == expected
    print(f"Second leaf {leaf}: third leaf below {expected}")
    for third, third_charge in sorted(bounded_leaves()):
        if leaf < third < expected:
            upper = bound_next_leaf(prefix + ((third, third_charge),))
            if upper <= third + 1:
                print(f"Third leaf {third}: impossible with second leaf {leaf}")
            else:
                print(f"Second leaf {leaf}, third leaf {third}: fourth leaf below {upper}")
