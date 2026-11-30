"""Check that the two-terminal case at a >= 14 needs two repeated primes <= 1500."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod


CUTOFF = 100_000
LARGE_REPEAT_THRESHOLD = 1_500
LARGE_REPEAT_CEILING = Fraction(250021, 250000)
MIN_ODD_ABUNDANCE = Fraction(32768, 16385)


@cache
def is_prime(n):
    return n > 1 and all(n % divisor for divisor in range(2, isqrt(n) + 1))


def odd_factors(n):
    n //= n & -n
    d = 3
    while d * d <= n:
        while n % d == 0:
            yield d
            n //= d
        d += 2
    if n > 1:
        yield n


def forest_prefixes(repeated):
    @cache
    def parents(base):
        result = []
        odd_part = base
        while 2 * odd_part - 1 <= CUTOFF:
            candidate = 2 * odd_part - 1
            while candidate <= CUTOFF:
                if candidate != repeated and is_prime(candidate):
                    result.append(candidate)
                candidate = 2 * candidate + 1
            odd_part *= repeated
        return tuple(result)

    @cache
    def prefixes(start):
        factor = Fraction(start + 1, start)
        result = [((start,), factor)]
        for parent in parents(start):
            for path, weight in prefixes(parent):
                result.append(((start,) + path, factor * weight))
        return tuple(result)

    for left, left_weight in prefixes(3):
        if 7 in left:
            continue
        for right, right_weight in prefixes(7):
            if not set(left).isdisjoint(right):
                continue
            weight = left_weight * right_weight
            yield (left[-1], right[-1]), weight

            for join in parents(left[-1] * right[-1]):
                for trunk, trunk_weight in prefixes(join):
                    yield (trunk[-1],), weight * trunk_weight


def verify():
    large_repeat_head = prod(
        Fraction(p * p + 1, p * p)
        for p in range(LARGE_REPEAT_THRESHOLD + 1, CUTOFF, 2)
        if is_prime(p)
    )
    assert large_repeat_head * Fraction(199998, 199997) < LARGE_REPEAT_CEILING

    def tail_ceiling(tip):
        first = min(CUTOFF + 1, 2 * (LARGE_REPEAT_THRESHOLD + 1) * tip - 1)
        return Fraction(first + 1, first - 1)

    crossings = Counter()
    for r in range(5, 251, 2):
        if r == 7 or not is_prime(r):
            continue

        for tips, lower in forest_prefixes(r):
            if lower >= 2:
                continue
            upper = lower * prod(tail_ceiling(tip) for tip in tips) * LARGE_REPEAT_CEILING
            assert upper < MIN_ODD_ABUNDANCE, (r, tips, lower, upper)

            max_power = upper / (MIN_ODD_ABUNDANCE - upper)
            power = r * r
            while power <= max_power:
                if lower * (1 + Fraction(1, power)) < 2:
                    crossings[power] += 1
                    factors = tuple(p for p in odd_factors(power + 1) if p <= LARGE_REPEAT_THRESHOLD)
                    has_square = len(set(factors)) != len(factors)
                    has_nonroot = any(p <= CUTOFF and p not in tips for p in factors)
                    assert has_square or has_nonroot, (power, tips, factors)
                power *= r

    assert crossings == {
        121: 4,
        169: 15,
        289: 1,
        361: 4,
        841: 1,
        1331: 10,
        1369: 1,
        1681: 2,
        4913: 1,
        12167: 2,
    }
    print(f"Excluded {sum(crossings.values())} feasible abundance intervals.")
    print("Counts by repeated prime power:", dict(sorted(crossings.items())))


if __name__ == "__main__":
    verify()
