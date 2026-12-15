"""Exact audit of critical-cut identities for experiment 2.

This is deliberately independent of ``ten/02_order.py``.  It checks the
one-row transition formula, the pure-dyadic complement identity, the
capacity crossing at the unique 2389 peak, and two limitations of the
structural observations.
"""

from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, prod


WALL_ROWS = (3, 7, 11, 13, 19, 37, 79, 109, 157, 313, 625)


def reduced_cut(rows):
    raw_den = 2 * prod(rows)
    raw_num = prod(x + 1 for x in rows)
    common = gcd(raw_num, raw_den)
    numerator = raw_num // common
    denominator = raw_den // common
    assert 0 < numerator < denominator
    return numerator, denominator, denominator - numerator


def v2(n):
    answer = 0
    while n % 2 == 0:
        answer += 1
        n //= 2
    return answer


def transition(rows, x):
    """Check the exact formula after deleting x from rows."""
    numerator, denominator, defect = reduced_cut(rows)
    h = gcd(x, denominator) * gcd(numerator, x + 1)
    smaller = tuple(y for y in rows if y != x)
    next_num, next_den, next_defect = reduced_cut(smaller)
    assert next_defect == (denominator + x * defect) // h
    assert Fraction(next_num, next_den) == Fraction(numerator * x,
                                                    denominator * (x + 1))
    if h > x:
        capacity_quotient = Fraction(denominator, h - x)
        assert next_defect == (
            Fraction(x, h) * defect
            + Fraction(h - x, h) * capacity_quotient
        )
    else:
        assert next_defect > defect
    return h, next_defect


def minimax(rows):
    cuts = {(): reduced_cut(())}
    values = {(): 1}
    for size in range(1, len(rows) + 1):
        for subset in combinations(rows, size):
            cuts[subset] = reduced_cut(subset)
            values[subset] = max(
                cuts[subset][2],
                min(values[subset[:i] + subset[i + 1:]]
                    for i in range(size)),
            )
    return values[tuple(rows)], cuts


# Check the transition identity on all 11 * 2^10 incidences.
for size in range(1, len(WALL_ROWS) + 1):
    for subset in combinations(WALL_ROWS, size):
        for row in subset:
            transition(subset, row)


# The unique large peak and the two forced reverse deletions.
full_num, full_den, full_defect = reduced_cut(WALL_ROWS)
assert (full_num, full_den, full_defect) == (2**18, 2**18 + 1, 1)

minus_109 = tuple(x for x in WALL_ROWS if x != 109)
peak = tuple(x for x in minus_109 if x != 37)
assert reduced_cut(minus_109) == (2**17, 132275, 1203)
assert reduced_cut(peak) == (2**16, 67925, 2389)

# The complement identity at the peak.
removed = (109, 37)
left = prod(Fraction(x + 1, x) for x in removed)
right = Fraction(2 ** (18 - 16) * 67925, 2**18 + 1)
assert left == right == Fraction(4180, 4033)
assert left - 1 == Fraction(2 ** (18 - 16) * 2389 - 1, 2**18 + 1)

# In a pure-dyadic state, deleting a full row x dividing the reduced
# denominator decreases the absolute defect exactly at this threshold.
for rows in (WALL_ROWS, minus_109, peak):
    numerator, denominator, defect = reduced_cut(rows)
    assert numerator & (numerator - 1) == 0
    s = numerator.bit_length() - 1
    for x in rows:
        if denominator % x:
            continue
        t = min(s, v2(x + 1))
        _, next_defect = transition(rows, x)
        capacity_quotient = Fraction(denominator, (2**t - 1) * x)
        assert next_defect == (
            Fraction(defect, 2**t)
            + Fraction(2**t - 1, 2**t) * capacity_quotient
        )
        assert (next_defect <= defect) == (
            (2**t - 1) * x * defect >= denominator
        )

# Before the peak every pure-preserving deletion raises the defect.  At the
# peak, 11 and 19 cross the threshold and lower it; 19 is the greedy choice.
assert all(transition(minus_109, x)[1] > 1203
           for x in minus_109 if 132275 % x == 0)
peak_moves = {x: transition(peak, x)[1] for x in peak if 67925 % x == 0}
assert peak_moves == {11: 2141, 13: 3807, 19: 1491}

# A relaxed model with distinct prime-power bases disproves the tempting
# inference that a large optimal peak must have a dyadic reduced numerator.
relaxed = (41, 49, 81, 125)
optimum, relaxed_cuts = minimax(relaxed)
assert optimum == 89
assert relaxed_cuts[(41, 49, 81)] == (100, 189, 89)
costs = []
for order in permutations(relaxed):
    costs.append(max(reduced_cut(order[:i])[2]
                     for i in range(1, len(order) + 1)))
assert min(costs) == 89

print("transition incidences", len(WALL_ROWS) * 2 ** (len(WALL_ROWS) - 1))
print("wall cuts", reduced_cut(WALL_ROWS), reduced_cut(minus_109),
      reduced_cut(peak))
print("peak moves", peak_moves)
print("relaxed non-dyadic peak", relaxed_cuts[(41, 49, 81)])
