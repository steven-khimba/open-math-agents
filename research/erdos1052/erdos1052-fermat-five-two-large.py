"""Verify the common two-large-recipient exclusion for proper (13, 29) sources."""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
CUNNINGHAM = run_path(str(DIRECTORY / 'erdos1052-fermat-five-cunningham.py'))
LAYER = CUNNINGHAM['LAYER']
ABUNDANCE = LAYER['PAIR']['ABUNDANCE']
FACTOR = LAYER['FACTOR']
FLOOR_ROOT = CUNNINGHAM['floor_root']
EXTERIOR_CAPS = {3: 1, 7: 1, 11: 2, 13: 1, 29: 1}
OUTSIDE_CAP = prod(prime**count for prime, count in EXTERIOR_CAPS.items())
EXPONENT_FLOORS = {17: 3, 19: 4}
FIVE_EXPONENT_CAP_BEFORE_SINGLETON = 1003


def visible_bounds(seed, phase, two_power, input_product, large_prime_floor):
    # The kth phase specifies the 2-adic valuation of the exponent on 5,
    # truncated at two. In phase zero, 5 already uses the exterior factor 3.
    seed_floor = 4 if seed == 641 else 2
    seed_next = (6 if seed == 641 and phase == 0 else seed_floor + 1)
    seed_abundance = ABUNDANCE(seed**seed_floor)
    seed_intervals = ((seed_abundance, seed_abundance),
                      (Fraction(1), ABUNDANCE(seed**seed_next)))
    sixtyone_intervals = [(ABUNDANCE(61**exponent), ABUNDANCE(61**exponent))
                          for exponent in range(2, 9)]
    sixtyone_intervals.append((Fraction(1), ABUNDANCE(61**9)))
    extra = ABUNDANCE(5**32) * ABUNDANCE((large_prime_floor + 1)**2)**2

    for seed_low, seed_high in seed_intervals:
        for sixtyone_low, sixtyone_high in sixtyone_intervals:
            low = seed_low * sixtyone_low
            high = seed_high * sixtyone_high * extra
            yield (low.numerator * input_product, low.denominator * two_power,
                   high.numerator * input_product, high.denominator * two_power)


def ordinary_windows(seed, input_power, residual_width, size, phase):
    input_product = seed**input_power * 5**4 * 61
    two_power = 2**size
    max_export = 2**(residual_width - size) * OUTSIDE_CAP
    visible = tuple(visible_bounds(seed, phase, two_power, input_product, max_export))
    forbidden_outputs = {5, 61, 641, seed}
    rows = size - 5
    first_output = input_product // two_power + 1
    first_output += int(first_output % 2 == 0)
    for output in range(first_output, max_export, 2):
        if any(output % prime == 0 for prime in forbidden_outputs):
            continue
        if phase == 0 and (output % 3 or output % 9 == 0):
            continue
        if phase == 1 and (output % 13 or output % 13**2 == 0):
            continue
        for low, low_scale, high, high_scale in visible:
            low_gap = output * low_scale - low
            if low_gap <= 0:
                continue
            high_gap = output * high_scale - high
            assert high_gap > 0, (seed, size, phase, output, 'unbounded first row')
            if not rows:
                continue
            lower = (low + low_gap - 1) // low_gap
            upper = high // high_gap if rows == 1 else 2 * output * high_scale // high_gap - 1
            if lower <= upper:
                yield (output, lower, upper, low, low_scale, high, high_scale)


def permitted_value(value, phase):
    return value % 4 == 1 and (phase != 0 or (value + 1) % 3 != 0)


def prime_powers(lower, upper, forbidden, output, phase):
    for exponent in range(2, upper.bit_length()):
        floor = max(3, FLOOR_ROOT(lower - 1, exponent) + 1)
        floor += int(floor % 2 == 0)
        ceiling = FLOOR_ROOT(upper, exponent)
        for prime in range(floor, ceiling + 1, 2):
            if prime in forbidden or output % prime == 0 or exponent < EXPONENT_FLOORS.get(prime, 2):
                continue
            value = prime**exponent
            if permitted_value(value, phase) and FACTOR(prime) == {prime: 1}:
                yield value, prime


def five_half_order(prime):
    order = prime - 1
    for divisor in FACTOR(order):
        while order % divisor == 0 and pow(5, order // divisor, prime) == 1:
            order //= divisor
    return order // 2 if order % 2 == 0 else None


def verify_shape(seed, input_power, residual_width, size, phase):
    windows = list(ordinary_windows(seed, input_power, residual_width, size, phase))
    seeded = {5, 61, seed}
    forbidden = seeded | EXTERIOR_CAPS.keys() | {641}
    large_prime_floor = 2**(residual_width - size) * OUTSIDE_CAP
    if size == 5:
        assert not windows
        return 0
    if size == 6:
        for output, lower, upper, *_ in windows:
            assert next(prime_powers(lower, upper, forbidden, output, phase), None) is None
        return 0

    maximum = max((high for _, _, high, *_ in windows), default=0)
    powers = []
    for prime in range(3, isqrt(maximum) + 1, 2):
        if prime in forbidden or FACTOR(prime) != {prime: 1}:
            continue
        value = prime**EXPONENT_FLOORS.get(prime, 2)
        while value <= maximum:
            if permitted_value(value, phase):
                powers.append((value, prime))
            value *= prime
    powers.sort()
    values = [value for value, _ in powers]
    candidates = set()
    for output, lower, upper, low, low_scale, high, high_scale in windows:
        for value, prime in powers[bisect_left(values, lower):bisect_right(values, upper)]:
            if output % prime == 0:
                continue
            low_gap = output * low_scale * value - low * (value + 1)
            if low_gap <= 0:
                continue
            high_gap = output * high_scale * value - high * (value + 1)
            assert high_gap > 0, (size, phase, output, value, 'unbounded second row')
            second_lower = max(value + 1, (low * (value + 1) + low_gap - 1) // low_gap)
            second_upper = high * (value + 1) // high_gap
            for second, other in prime_powers(second_lower, second_upper, forbidden | {prime},
                                               output, phase):
                candidates.add((output, value, prime, second, other))

    for output, value, prime, second, other in candidates:
        outgoing = Counter(FACTOR(output))
        recipients = Counter(FACTOR((value + 1) // 2)) + Counter(FACTOR((second + 1) // 2))
        possible_internal = seeded | {prime, other}
        # A recipient at or below the common floor cannot be a large row.
        # Its multiplicity must be covered by the exact outgoing product.
        if any(p <= large_prime_floor and p not in possible_internal
               and recipients[p] > outgoing[p] for p in recipients):
            continue
        # Every large recipient still unaccounted for must occupy one of the
        # two rows forced by the shift of 5. Each half-order must divide its exponent.
        large = {p for p in recipients if p > large_prime_floor and p not in possible_internal}
        if len(large) > 2:
            continue
        half_orders = [five_half_order(p) for p in sorted(large)]
        if any(order is None or min((order & -order).bit_length() - 1, 2) != phase
               for order in half_orders):
            continue
        assert lcm(*half_orders) > FIVE_EXPONENT_CAP_BEFORE_SINGLETON, (
            output, value, second, half_orders)
    return len(candidates)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    stages = ((641, 2, 14, (5, 6, 7)), (205_441, 1, 13, (5, 6)))
    counts = {}
    for seed, power, total, sizes in stages:
        for size in sizes:
            for phase in range(3):
                counts[seed, size, phase] = verify_shape(seed, power, total, size, phase)
    print('Proper sources with two large recipients and exponent on 5 at least 32 are excluded.')
    print('Seven-row ordinary pairs tested by phase:', tuple(counts[641, 7, p] for p in range(3)))


if __name__ == '__main__':
    verify()
