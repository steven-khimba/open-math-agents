#!/usr/bin/env python3
"""Check the sole remaining squarefree stationary denominator."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm

DENOMINATOR = 1093


def step(numerator):
    shifted = numerator + DENOMINATOR
    power_of_two = shifted & -shifted
    return shifted // power_of_two, power_of_two.bit_length() - 1


assert pow(2, 364, DENOMINATOR) == 1
assert all(pow(2, 364 // p, DENOMINATOR) != 1 for p in (2, 7, 13))
assert pow(2, 10, 11) == 1
assert pow(2, 5, 11) != 1 and pow(2, 2, 11) != 1
assert pow(2, 6, 11) + 1 == 10

seen = set()
cycles = []
for initial in range(1, DENOMINATOR, 2):
    if initial in seen or gcd(initial, DENOMINATOR) != 1:
        continue
    numerator = initial
    valuations = []
    while numerator not in seen:
        seen.add(numerator)
        numerator, valuation = step(numerator)
        valuations.append(valuation)
    assert numerator == initial
    cycles.append((initial, len(valuations), sum(valuations),
                   sum(valuation % 2 == 0 for valuation in valuations)))

assert cycles == [(1, 182, 364, 62), (5, 182, 364, 62), (7, 182, 364, 56)]
print("initial, cycle length, dyadic span, even shifts")
for cycle in cycles:
    print(*cycle)

# A zero in the supplier column marks a prime in the fixed core.
# None marks the separately established reserve-11 certificate.
progressions = [
    (4, 11, None), (10, 67, 0), (11, 179, 5), (18, 379, 5),
    (42, 883, 17), (58, 6619, 331), (69, 659, 5), (102, 619, 5),
    (123, 187139, 5), (129, 136067, 17), (161, 2579, 5), (166, 166667, 17),
    (194, 68683, 7), (215, 26723, 17), (222, 28099, 5),
    (237, 37619, 5), (249, 2339, 5),
]


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def prime_divisors(n):
    remaining = n
    divisor = 2
    factors = []
    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            factors.append(divisor)
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1
    if remaining > 1:
        factors.append(remaining)
    return factors


def verify_progressions(core, rows, reserved_supplier=None):
    for order, modulus, supplier in rows:
        assert prime(modulus) and modulus % 4 == 3
        assert pow(2, modulus - 1, modulus) == 1
        assert all(pow(2, (modulus - 1) // p, modulus) != 1
                   for p in prime_divisors(modulus - 1))
        half = (modulus - 1) // 2
        assert pow(2, order, half) == 1
        assert all(pow(2, order // p, half) != 1 for p in prime_divisors(order))
        if supplier is None:
            assert modulus == 11 and reserved_supplier == 19
        elif supplier == 0:
            assert modulus in core
        else:
            assert supplier in core or (supplier == 5 and reserved_supplier == 19)
            assert (modulus + 1) % supplier == 0 and modulus != reserved_supplier


def density_of(rows):
    orders = [order for order, _, _ in rows]
    return sum(
        Fraction((-1)**(size + 1), lcm(*subset))
        for size in range(1, len(orders) + 1)
        for subset in combinations(orders, size)
    )


verify_progressions({7, 17, 67, 83, 331, 661}, progressions, reserved_supplier=19)
density = density_of(progressions)
assert density == Fraction(1126147525711871, 2650536765981951)
print(f"core 3^11: checked {len(progressions)} exponent progressions, density {density}")

common = [(11, 179, 5), (69, 659, 5), (123, 187139, 5)]
progressions_13 = common + [
    (6, 19, 0), (10, 67, 17), (28, 59, 5), (29, 467, 13),
    (68, 263171, 7), (92, 2027, 13), (124, 769547, 13),
]
progressions_19 = common + [
    (4, 11, 0), (6, 19, 5), (29, 467, 13), (70, 145267, 23),
]
for exponent, core, rows in (
    (13, {5, 7, 13, 17, 19, 103, 617, 398581}, progressions_13),
    (19, {5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917}, progressions_19),
):
    verify_progressions(core, rows)
    print(f"core 3^{exponent}: checked {len(rows)} exponent progressions, density {density_of(rows)}")
