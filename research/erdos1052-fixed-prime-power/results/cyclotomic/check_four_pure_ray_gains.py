"""Exact four-leaf-ray screen using successive coupled prefix bands."""

from argparse import ArgumentParser
from fractions import Fraction
from math import prod

from check_three_pure_ray_gains import (
    leaf_primes,
    lower_remaining_gain,
    screened_prefixes,
    sweep,
    upper_start,
)
from check_two_pure_ray_gains import normalize_gain


def next_start_bound(starts, remaining, target):
    base = Fraction(prod(prime + 1 for prime in starts)) / target
    candidate = starts[-1] + 1
    while candidate < 1 << 34:
        remaining_upper = Fraction(candidate + 1, candidate - 1)**remaining
        band = sweep(
            starts, base, base * remaining_upper, depth_limit=42, width_limit=768,
            successor_options=screened_prefixes,
        )
        if band is not None:
            return candidate - 1
        candidate *= 2
    raise AssertionError((starts, target, "unresolved coupled band"))


def starts_for_target(target):
    for first in leaf_primes(upper_start(target, 4)):
        remaining = lower_remaining_gain(first, target)
        if remaining >= target:
            continue
        for second in leaf_primes(upper_start(remaining, 3)):
            if second <= first:
                continue
            prefix = (first, second)
            numerator = prod(prime + 1 for prime in prefix)
            if Fraction(numerator, first * second) >= target:
                continue
            if Fraction(first + 1, first - 1) * Fraction(second + 1, second - 1)**3 <= target:
                continue
            cap = next_start_bound(prefix, 2, target)
            for third in leaf_primes(cap):
                if third <= second:
                    continue
                prefix = (first, second, third)
                numerator = prod(prime + 1 for prime in prefix)
                if Fraction(numerator, prod(prefix)) >= target:
                    continue
                upper = Fraction(
                    (first + 1) * (second + 1), (first - 1) * (second - 1)
                ) * Fraction(third + 1, third - 1)**2
                if upper <= target:
                    continue
                cap = next_start_bound(prefix, 1, target)
                for fourth in leaf_primes(cap):
                    if fourth > third:
                        yield first, second, third, fourth


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--exponents", nargs="+", type=int, default=list(range(1,20)))
    args = parser.parse_args()
    print("J  quadruples  depth  width  largest enumerated start")
    for exponent in args.exponents:
        target = normalize_gain(Fraction(3)**exponent)
        assert 1 < target < 2
        count = deepest = widest = largest = 0
        for starts in starts_for_target(target):
            largest = max(largest, starts[-1])
            product = Fraction(prod(prime + 1 for prime in starts)) / target
            result = sweep(starts, product, depth_limit=48, width_limit=4096,
                           successor_options=screened_prefixes)
            assert result is not None, (exponent, starts, "unresolved quadruple")
            depth, width = result
            if depth:
                count += 1
                deepest = max(deepest, depth)
                widest = max(widest, width)
        print(exponent, count, deepest, widest, largest)


if __name__ == "__main__":
    main()
