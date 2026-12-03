"""Exact three-ray exclusion using a certified one-sided pair prefix band."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod

from check_two_pure_ray_gains import floor, is_prime, normalize_gain, ordinary_primes


@lru_cache(maxsize=256)
def leaf_primes(limit):
    possible = []
    charge = 1
    while 2 * charge - 1 <= limit:
        power = 2 * charge
        while power - 1 <= limit:
            if power - 1 >= 5 and is_prime(power - 1):
                possible.append(power - 1)
            power *= 2
        charge *= 3
    return tuple(sorted(possible))


def upper_start(gain, count):
    """If the remaining starts are at least p, their gain is < ((p+1)/(p-1))^count."""
    upper = 8
    while Fraction(upper + 1, upper - 1)**count > gain:
        upper *= 2
    lower = upper // 2
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if Fraction(middle + 1, middle - 1)**count > gain:
            lower = middle
        else:
            upper = middle
    return upper - 1


def lower_remaining_gain(first, target):
    reference = Fraction(first + 1) / target
    if reference >= first:
        return target
    front = max(reference, first - 1)
    for depth in range(1, 150):
        scale = 1 << depth
        rounded = floor(scale * front) + 1
        if rounded % 2 and (rounded % 3 != 1 or not is_prime(rounded)):
            return Fraction(rounded, scale) / reference
    raise AssertionError((first, target, "unresolved right shadow"))


def first_two_starts(target, starts):
    for first in starts(upper_start(target, 3)):
        remaining = lower_remaining_gain(first, target)
        if remaining >= target:
            continue
        for second in starts(upper_start(remaining, 2)):
            if second <= first:
                continue
            if (Fraction((first + 1) * (second + 1), first * second) < target
                < Fraction(first + 1, first - 1) * Fraction(second + 1, second - 1)**2):
                yield first, second


@lru_cache(maxsize=16384)
def next_prefixes(prefix):
    marked = 2 * prefix
    prime = marked + 1
    if prime % 3 == 1 and is_prime(prime):
        return marked + 1, marked
    return (marked + 1,)


@lru_cache(maxsize=16384)
def passes_prime_screen(number):
    if number < 2:
        return False
    # Every rejection is a divisibility or strong compositeness witness.
    # An unrecognized composite merely survives as an extra candidate.
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if number % prime == 0:
            return number == prime
    odd_part = number - 1
    exponent = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        exponent += 1
    for base in (2, 3, 5, 7, 11, 13, 17):
        value = pow(base, odd_part, number)
        if value in (1, number - 1):
            continue
        for _ in range(exponent - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False
    return True


@lru_cache(maxsize=16384)
def screened_prefixes(prefix):
    marked = 2 * prefix
    prime = marked + 1
    if prime % 3 == 1 and passes_prime_screen(prime):
        return marked + 1, marked
    return (marked + 1,)


def sweep(starts, lower, upper=None, *, depth_limit=36, width_limit=1024,
          successor_options=next_prefixes):
    """Return (depth, width) after extinction; None means no certificate."""
    initial = tuple(start - 1 for start in starts)
    if prod(starts) <= lower:
        return 0, 0
    if prod(initial) >= (lower if upper is None else upper):
        return 0, 0
    layer = [(initial, frozenset(starts))]
    widest = 1
    for depth in range(1, depth_limit + 1):
        next_layer = []
        scale = 1 << (len(starts) * depth)
        scaled_lower = lower.numerator * scale
        high_target = lower if upper is None else upper
        scaled_upper = high_target.numerator * scale
        for prefixes, seen in layer:
            for next_floors in product(*(successor_options(prefix) for prefix in prefixes)):
                if prod(next_floors) * high_target.denominator >= scaled_upper:
                    continue
                if prod(prefix + 1 for prefix in next_floors) * lower.denominator <= scaled_lower:
                    continue
                marked = [prefix + 1 for prefix in next_floors if prefix % 2 == 0]
                if len(set(marked)) != len(marked) or any(prime in seen for prime in marked):
                    continue
                next_layer.append((next_floors, seen.union(marked)))
                if len(next_layer) > width_limit:
                    return None
        if not next_layer:
            return depth, widest
        widest = max(widest, len(next_layer))
        layer = next_layer
    return None


def third_start_bound(first, second, target):
    pair_product = Fraction((first + 1) * (second + 1)) / target
    cap = second + 1
    while cap < 1 << 25:
        result = sweep((first, second), pair_product,
                       pair_product * (1 + Fraction(2, cap - 1)),
                       depth_limit=32, width_limit=128)
        if result is not None:
            return cap - 1, result[0]
        cap *= 2
    raise AssertionError((first, second, target, "unresolved pair band"))


def exclude_triples(target, starts):
    first_pairs = triples = deepest = widest = max_third = max_band_depth = 0
    for first, second in first_two_starts(target, starts):
        first_pairs += 1
        cap, band_depth = third_start_bound(first, second, target)
        max_third = max(max_third, cap)
        max_band_depth = max(max_band_depth, band_depth)
        for third in starts(cap):
            if third <= second:
                continue
            mantissa_product = Fraction((first + 1) * (second + 1) * (third + 1)) / target
            result = sweep((first, second, third), mantissa_product)
            assert result is not None, (first, second, third, target, "unresolved triple")
            depth, width = result
            if depth:
                triples += 1
                deepest = max(deepest, depth)
                widest = max(widest, width)
    return first_pairs, triples, deepest, widest, max_third, max_band_depth


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ordinary", action="store_true", help="allow arbitrary ordinary prime starts")
    parser.add_argument("--exponents", nargs="+", type=int, default=list(range(1, 20)))
    args = parser.parse_args()
    starts = ordinary_primes if args.ordinary else leaf_primes
    print("starts:", "ordinary primes" if args.ordinary else "ordinary leaves")
    print("J  start-pairs  triples  depth  width  third-cap  band-depth")
    totals = [0] * 6
    for exponent in args.exponents:
        target = normalize_gain(Fraction(3)**exponent)
        assert 1 < target < 2
        results = exclude_triples(target, starts)
        print(exponent, *results)
        totals[0] += results[0]
        totals[1] += results[1]
        totals[2:] = [max(before, current) for before, current in zip(totals[2:], results[2:])]
    print("totals/maxima", *totals)


if __name__ == "__main__":
    main()
