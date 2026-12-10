#!/usr/bin/env python3
"""Replay exact controls and two-repeat minima for the physical-cycle bound."""

from fractions import Fraction
from itertools import combinations
from math import prod


def prime(value):
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 1
    return True


def row_factor(value):
    return Fraction(2 * value, value + 1)


def valuation_two(value):
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return exponent


def path_terminal_bound(source, simple_rows, terminal_power):
    """Check every selected physical edge and return the exact cycle factor."""
    rows = (source,) + tuple(simple_rows)
    targets = tuple(simple_rows) + (terminal_power,)
    total_cost = 0
    for row, target in zip(rows, targets):
        assert row % 2 == 1 and target % 2 == 1
        cost = valuation_two(row + 1)
        total_cost += cost
        assert (1 << cost) * target <= row + 1
    exact_factor = prod((row_factor(row) for row in rows), start=Fraction(1))
    abundance = prod((Fraction(row + 1, row) for row in rows), start=Fraction(1))
    cost_factor = Fraction(1 << total_cost, 1) / abundance
    assert terminal_power * cost_factor <= source
    assert cost_factor >= exact_factor
    assert terminal_power * exact_factor <= source
    assert terminal_power * Fraction(3, 2) ** len(rows) <= source
    return exact_factor


# The 9 -> 5 -> 3 self-cycle.  The cycle leaves one exterior copy of 3.
self_factor = path_terminal_bound(9, (5,), 3)
assert self_factor == 3
assert Fraction(9, 3) == self_factor

# The 25 -> 13 -> 7^2 -> 5^2 two-repeat component.
pair_factor = (
    path_terminal_bound(25, (13,), 7)
    * path_terminal_bound(49, (), 25)
)
pair_complement = Fraction(25 * 49, 7 * 25)
assert pair_factor == pair_complement == 7


def universal_minimum(simple_count, primes):
    """Minimise over distinct bases and the two choices of repeated bases."""
    best = None
    best_data = None
    for bases in combinations(primes, simple_count + 2):
        for repeated in combinations(bases, 2):
            repeated = set(repeated)
            rows = tuple(base * base if base in repeated else base for base in bases)
            value = prod((row_factor(row) for row in rows), start=Fraction(1))
            if best is None or value < best:
                best = value
                best_data = (bases, tuple(sorted(repeated)), rows)
    return best, best_data


primes = tuple(value for value in range(3, 44, 2) if prime(value))
expected = (
    (Fraction(45, 13), ((3, 5), (3, 5), (9, 25)), 5),
    (Fraction(147, 26), ((3, 5, 7), (5, 7), (3, 25, 49)), 7),
    (Fraction(5929, 610), ((3, 5, 7, 11), (7, 11), (3, 5, 49, 121)), 11),
    (
        Fraction(143143, 8296),
        ((3, 5, 7, 11, 13), (11, 13), (3, 5, 7, 121, 169)),
        19,
    ),
)

for simple_count, (want_value, want_data, want_odd_ceiling) in enumerate(expected):
    value, data = universal_minimum(simple_count, primes)
    assert value == want_value
    assert data == want_data
    odd_ceiling = 1
    while odd_ceiling < value:
        odd_ceiling += 2
    assert odd_ceiling == want_odd_ceiling

print("physical-cycle controls: exact")
print("two-repeat minima:", tuple(value for value, _, _ in expected))
print("odd integral thresholds:", tuple(threshold for _, _, threshold in expected))
