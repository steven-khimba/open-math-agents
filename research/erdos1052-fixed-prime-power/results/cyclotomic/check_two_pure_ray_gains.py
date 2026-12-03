"""Exact finite exclusions for two ordinary pure rays of combined gain in (1, 2)."""

from fractions import Fraction
from functools import lru_cache
from math import isqrt


@lru_cache(maxsize=16384)
def is_prime(number):
    return number >= 2 and all(number % divisor for divisor in range(2, isqrt(number) + 1))


@lru_cache(maxsize=256)
def ordinary_primes(limit):
    return tuple(number for number in range(5, limit + 1, 2) if is_prime(number))


def floor(value):
    return value.numerator // value.denominator


def first_start_bound(gain):
    bound = 8
    while Fraction(bound + 1, bound - 1)**2 >= gain:
        bound *= 2
    low = bound // 2
    while low + 1 < bound:
        middle = (low + bound) // 2
        if Fraction(middle + 1, middle - 1)**2 < gain:
            bound = middle
        else:
            low = middle
    return bound - 1


def second_start_bound(first, gain):
    reference = Fraction(first + 1) / gain
    if reference >= first:
        return 0, 0
    if reference < first - 1:
        clearance = first - 1 - reference
        return 1 + floor(2 * reference / clearance), 0

    depth = 1
    while True:
        scale = 1 << depth
        rounded = floor(scale * reference) + 1
        if rounded % 2 and (rounded % 3 != 1 or not is_prime(rounded)):
            clearance = Fraction(rounded, scale) - reference
            return 1 + floor(2 * reference / clearance), depth
        depth += 1


def split_interval(lower, upper, scale, scaled_product):
    breakpoints = {lower, upper}
    next_first = floor(scale * lower) + 1
    first_grid = Fraction(next_first, scale)
    if lower < first_grid < upper:
        assert Fraction(next_first + 1, scale) >= upper
        breakpoints.add(first_grid)
    next_second = floor(scaled_product / upper) + 1
    second_grid = scaled_product / next_second
    if lower < second_grid < upper:
        assert scaled_product / (next_second + 1) <= lower
        breakpoints.add(second_grid)
    ordered = sorted(breakpoints)
    return zip(ordered, ordered[1:])


def sweep(first, second, gain, maximum_depth=50):
    product = Fraction((first + 1) * (second + 1)) / gain
    lower = max(Fraction(first - 1), product / second)
    upper = min(Fraction(first), product / (second - 1))
    if lower >= upper:
        return 0, 0
    intervals = [(lower, upper, frozenset((first, second)))]
    width = 1
    for depth in range(1, maximum_depth + 1):
        scale = 1 << depth
        scaled_product = scale * product
        next_intervals = []
        for lower, upper, seen in intervals:
            for left, right in split_interval(lower, upper, scale, scaled_product):
                middle = (left + right) / 2
                prefixes = (floor(scale * middle) + 1, floor(scaled_product / middle) + 1)
                updated = seen
                for rounded in prefixes:
                    if rounded % 2 == 0:
                        continue
                    if rounded in updated or rounded % 3 != 1 or not is_prime(rounded):
                        break
                    updated = updated | {rounded}
                else:
                    next_intervals.append((left, right, updated))
        intervals = next_intervals
        width = max(width, len(intervals))
        if not intervals:
            return depth, width
    raise AssertionError(f"Unresolved target {gain} with starts {first},{second}")


def exclude_target(gain):
    assert 1 < gain < 2
    count = deepest = width = second_bound = shadow_depth = 0
    first_bound = first_start_bound(gain)
    for first in ordinary_primes(first_bound):
        cap, bound_depth = second_start_bound(first, gain)
        second_bound = max(second_bound, cap)
        shadow_depth = max(shadow_depth, bound_depth)
        for second in ordinary_primes(cap):
            if second <= first:
                continue
            product = (first + 1) * (second + 1)
            if not Fraction(product, first * second) < gain < Fraction(
                product, (first - 1) * (second - 1)
            ):
                continue
            count += 1
            depth, live = sweep(first, second, gain)
            deepest = max(deepest, depth)
            width = max(width, live)
    return count, deepest, width, first_bound, second_bound, shadow_depth


def normalize_gain(value):
    while value < 1:
        value *= 2
    while value >= 2:
        value /= 2
    return value


def main():
    total = deepest = widest = max_first = max_second = max_shadow = 0
    print("J  pairs  max-depth  max-width")
    for exponent in range(1, 20):
        gain = normalize_gain(Fraction(3**exponent))
        count, depth, width, first, second, shadow = exclude_target(gain)
        print(f"{exponent:2} {count:6} {depth:10} {width:10}")
        total += count
        deepest = max(deepest, depth)
        widest = max(widest, width)
        max_first = max(max_first, first)
        max_second = max(max_second, second)
        max_shadow = max(max_shadow, shadow)
    assert (total, deepest, widest) == (18745, 22, 12)
    print(f"Excluded {total:,} starting pairs by depth {deepest}; widest layer {widest}.")
    print(f"Bounds: first start {max_first}, second start {max_second}, "
          f"rational-shadow depth {max_shadow}.")


if __name__ == "__main__":
    main()
