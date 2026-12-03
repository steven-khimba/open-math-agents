"""Exact five-leaf-ray screen at selected targets, using coupled prefix bands."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod

from check_three_pure_ray_gains import (
    leaf_primes,
    lower_remaining_gain,
    passes_prime_screen,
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
            starts, base, base * remaining_upper, depth_limit=44, width_limit=1550,
            successor_options=screened_prefixes,
        )
        if band is not None:
            return candidate - 1
        candidate *= 2
    raise AssertionError((starts, target, "unresolved coupled band"))


def right_frontier_bound(starts, target):
    """Lower bound for admissible products above target, or None if none exist."""
    dimension = len(starts)
    initial = tuple(prime - 1 for prime in starts)
    if prod(starts) <= target:
        return None
    if prod(initial) > target:
        return Fraction(prod(initial))

    barrier = None
    layer = [(initial, frozenset(starts))]
    for depth in range(1, 91):
        scale = 1 << (dimension * depth)
        scaled_target = target.numerator * scale
        next_layer = []
        for prefixes, seen in layer:
            for floors in product(*(screened_prefixes(value) for value in prefixes)):
                if prod(value + 1 for value in floors) * target.denominator <= scaled_target:
                    continue
                marked = [value + 1 for value in floors if value % 2 == 0]
                if len(marked) != len(set(marked)) or any(prime in seen for prime in marked):
                    continue
                lower = prod(floors)
                if lower * target.denominator > scaled_target:
                    endpoint = Fraction(lower, scale)
                    barrier = endpoint if barrier is None else min(barrier, endpoint)
                else:
                    next_layer.append((floors, seen.union(marked)))
        if not next_layer:
            return barrier
        layer = next_layer
    raise AssertionError((starts, target, "unresolved right frontier"))


@lru_cache(maxsize=256)
def screened_starts(limit):
    possible = []
    charge = 1
    while 2 * charge - 1 <= limit:
        power = 2 * charge
        while power - 1 <= limit:
            if power - 1 >= 5 and passes_prime_screen(power - 1):
                possible.append(power - 1)
            power *= 2
        charge *= 3
    return tuple(sorted(possible))


def starts_for_target(target, starts=(), *, frontier=False):
    remaining = 5 - len(starts)
    if not remaining:
        yield starts
        return
    if not starts:
        cap = upper_start(target, remaining)
    elif len(starts) == 1:
        lower = lower_remaining_gain(starts[0], target)
        if lower >= target:
            return
        cap = upper_start(lower, remaining)
    elif frontier:
        base = Fraction(prod(prime + 1 for prime in starts)) / target
        barrier = right_frontier_bound(starts, base)
        if barrier is None:
            return
        cap = upper_start(barrier / base, remaining)
    else:
        cap = next_start_bound(starts, remaining, target)

    numerator = prod(prime + 1 for prime in starts)
    lower_gain = Fraction(numerator, prod(starts))
    upper_gain = Fraction(numerator, prod(prime - 1 for prime in starts))
    start_candidates = screened_starts(cap) if frontier else leaf_primes(cap)
    for prime in start_candidates:
        if starts and prime <= starts[-1]:
            continue
        if lower_gain * Fraction(prime + 1, prime) >= target:
            continue
        if upper_gain * Fraction(prime + 1, prime - 1)**remaining <= target:
            continue
        yield from starts_for_target(target, (*starts, prime), frontier=frontier)


FRONTIER_EXPONENTS = frozenset({4, 7, 11, -18, 16, -15, -13, 19, -10, -8, -6, -1})


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--exponents", nargs="+", type=int, default=[*range(-19, 0), *range(1, 20)])
    parser.add_argument("--method", choices=("auto", "band", "frontier"), default="auto")
    args = parser.parse_args()
    print("J method quintuples depth width largest_enumerated_start")
    total = max_depth = max_width = max_start = 0
    for exponent in args.exponents:
        target = normalize_gain(Fraction(3)**exponent)
        assert 1 < target < 2
        count = deepest = widest = largest = 0
        frontier = args.method == "frontier" or (args.method == "auto" and exponent in FRONTIER_EXPONENTS)
        for starts in starts_for_target(target, frontier=frontier):
            largest = max(largest, starts[-1])
            product = Fraction(prod(prime + 1 for prime in starts)) / target
            result = sweep(starts, product, depth_limit=48, width_limit=10000,
                           successor_options=screened_prefixes)
            assert result is not None, (exponent, starts, "unresolved quintuple")
            depth, width = result
            if depth:
                count += 1
                deepest = max(deepest, depth)
                widest = max(widest, width)
        print(exponent, "frontier" if frontier else "band", count, deepest, widest, largest)
        total += count
        max_depth = max(max_depth, deepest)
        max_width = max(max_width, widest)
        max_start = max(max_start, largest)
    print("total/maxima", total, max_depth, max_width, max_start)


if __name__ == "__main__":
    main()
