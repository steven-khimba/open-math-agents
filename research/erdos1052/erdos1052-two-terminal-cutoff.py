"""Check the finite forest cutoff for terminal primes 3 and 7."""

from fractions import Fraction
from functools import cache
from math import isqrt, prod


CUTOFF = 100_000
REPEATED_LIMIT = 250
REPEATED_PRODUCT_CEILING = Fraction(100063, 100000)
MIN_ODD_ABUNDANCE = Fraction(32768, 16385)


@cache
def is_prime(n):
    return n > 1 and all(n % divisor for divisor in range(2, isqrt(n) + 1))


def parent_candidates(odd_part):
    """Enumerate primes with this exact odd part in their successor."""
    candidate = 2 * odd_part - 1
    while candidate <= CUTOFF:
        if is_prime(candidate):
            yield candidate
        candidate = 2 * candidate + 1


@cache
def path_prefixes(start):
    """Include every possible stopping point of an ascending unary path."""
    weight = Fraction(start + 1, start)
    prefixes = [((start,), weight)]
    for parent in parent_candidates(start):
        for path, tail_weight in path_prefixes(parent):
            prefixes.append(((start,) + path, weight * tail_weight))
    return tuple(prefixes)


def forest_prefixes():
    for left, left_weight in path_prefixes(3):
        for right, right_weight in path_prefixes(7):
            if not set(left).isdisjoint(right):
                continue
            weight = left_weight * right_weight
            yield (left, right), weight

            for join in parent_candidates(left[-1] * right[-1]):
                for trunk, trunk_weight in path_prefixes(join):
                    yield (left, right, trunk), weight * trunk_weight


def simple_tail_ceiling(tip):
    first_omitted = min(CUTOFF + 1, 2 * (REPEATED_LIMIT + 1) * tip - 1)
    return Fraction(first_omitted + 1, first_omitted - 1)


def verify():
    assert (2**10 + 1) % (5**2) == 0
    assert (2**12 + 1) % 17 == 0 and (17 + 1) % (3**2) == 0
    repeated_head = prod(
        Fraction(p * p + 1, p * p)
        for p in range(REPEATED_LIMIT + 1, 30_001, 2)
        if is_prime(p)
    )
    assert repeated_head * Fraction(59998, 59997) < REPEATED_PRODUCT_CEILING

    shape_counts = {2: 0, 3: 0}
    highest_below = Fraction(0)
    lowest_above = None
    for paths, lower in forest_prefixes():
        shape_counts[len(paths)] += 1
        if lower > 2:
            lowest_above = lower if lowest_above is None else min(lowest_above, lower)
        else:
            tips = (paths[0][-1], paths[1][-1]) if len(paths) == 2 else (paths[2][-1],)
            upper = lower * prod(simple_tail_ceiling(tip) for tip in tips)
            upper *= REPEATED_PRODUCT_CEILING
            assert upper < MIN_ODD_ABUNDANCE, (paths, lower, upper)
            highest_below = max(highest_below, upper)

    assert shape_counts == {2: 540, 3: 145}
    assert highest_below < Fraction(199_986, 100_000)
    assert lowest_above is not None and lowest_above > Fraction(200_391, 100_000)
    print(f"Excluded {shape_counts[2]} unjoined and {shape_counts[3]} joined forests.")
    print(f"Largest upper endpoint below {MIN_ODD_ABUNDANCE}: {highest_below}")
    print(f"Smallest lower endpoint above 2: {lowest_above}")


if __name__ == "__main__":
    verify()
