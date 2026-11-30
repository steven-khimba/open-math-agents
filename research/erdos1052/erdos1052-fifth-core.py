"""Certify the last exponent class for the sole repeated core 5^4."""

import importlib.util
from bisect import bisect_right
from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path


def load_sole_core():
    path = Path(__file__).with_name("erdos1052-small-sole-core.py")
    spec = importlib.util.spec_from_file_location("sole_core", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sole_core = load_sole_core()
could_be_prime = sole_core.could_be_prime
MAX_HORIZON = 70_420_797_089_719_367
UPPER = Fraction(125, 64)


def mersenne_tail_bounds():
    exponents = (2, *range(3, 128, 2))
    candidates = tuple(
        (1 << k) - 1 for k in exponents
        if could_be_prime(k) and could_be_prime((1 << k) - 1)
    )
    # For odd k >= 129, 2/(2^k - 2) <= 4/2^k, then sum geometrically.
    bounds = [Fraction(16, 3 * 2**129)]
    for p in reversed(candidates):
        bounds.append(bounds[-1] + Fraction(2, p - 1))
    return candidates, tuple(reversed(bounds))


MERSENNES, MERSENNE_TAILS = mersenne_tail_bounds()


def mersenne_tail(cutoff):
    return MERSENNE_TAILS[bisect_right(MERSENNES, cutoff)]


@cache
def minimum_abundance(width):
    a = max(34, width - 1)
    while a % 4 != 2 or a % 3 == 0 or a % 5 == 0:
        a += 1
    return UPPER * Fraction(2**a, 2**a + 1)


def bounded_subsets(roots, maximum, start=0, odd_part=1, children=()):
    yield odd_part, children
    for i in range(start, len(roots)):
        q = roots[i]
        next_part = odd_part * q
        if next_part > maximum:
            break
        yield from bounded_subsets(roots, maximum, i + 1, next_part, children + (q,))


def next_vertices(roots, debt, unavailable, seen, horizon):
    for odd_part, children in bounded_subsets(roots, (horizon + 1) // 2):
        for charge in range(debt + 1):
            if 2 * odd_part > horizon + 1:
                break
            twos = max(1, ((seen + 1) // odd_part).bit_length())
            successor = odd_part << twos
            while successor <= horizon + 1:
                p = successor - 1
                if p not in unavailable and could_be_prime(p):
                    yield p, children, charge, twos
                successor *= 2
                twos += 1
            odd_part *= 5


def verify():
    # Every exponent in this branch has 5 dividing its seed.
    forced, debt, width = sole_core.forced_closure(5, 4, seed=5)
    assert forced == {79, 157, 313} and debt == 2 and width == 7
    abundance = Fraction(626, 625) * prod(Fraction(p + 1, p) for p in forced)
    assert UPPER == 2 / abundance

    unavailable = forced | {5}
    stack = [(2, Fraction(1), (), debt, width)]
    visited = greatest_horizon = 0
    while stack:
        seen, weight, roots, debt, width = stack.pop()
        visited += 1
        lower = minimum_abundance(width)
        assert weight < lower, (seen, weight, roots, debt, width)
        deficit = 1 - weight / lower

        # A vertex at or below this threshold would already overshoot UPPER.
        cutoff = max(seen, int(weight / (UPPER - weight)))
        coefficient = 2 * (len(roots) + debt)
        if Fraction(coefficient, cutoff) + mersenne_tail(cutoff) < deficit:
            continue

        horizon = max(cutoff, int(coefficient / deficit) + 1)
        adjusted = deficit - mersenne_tail(horizon)
        if adjusted > 0:
            horizon = max(horizon, int(coefficient / adjusted) + 1)
        else:
            horizon = max(horizon, int(Fraction(coefficient + 8) / deficit) + 1)
        assert horizon <= MAX_HORIZON
        assert Fraction(coefficient, horizon) + mersenne_tail(horizon) < deficit
        greatest_horizon = max(greatest_horizon, horizon)

        for p, children, charge, twos in next_vertices(roots, debt, unavailable, cutoff, horizon):
            next_weight = weight * Fraction(p + 1, p)
            assert next_weight < UPPER
            next_roots = tuple(sorted([q for q in roots if q not in children] + [p]))
            stack.append((p, next_weight, next_roots, debt - charge, width + twos))

    assert visited == 203_535 and greatest_horizon == MAX_HORIZON
    print(f"Excluded the remaining 5^4 branch in {visited:,} states.")
    print(f"Largest adaptive horizon: {greatest_horizon:,}.")


if __name__ == "__main__":
    verify()
