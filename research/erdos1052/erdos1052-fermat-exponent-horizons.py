#!/usr/bin/env python3
"""Certify central exponent bounds for the two remaining simple pairs."""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
ORDERED = SOURCE['ORDERED']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']


def next_row_bound(target, width):
    numerator, denominator = target.as_integer_ratio()
    return width * numerator // (numerator - denominator) - 1


def repeated_powers(limit, last, occupied, floors):
    root = isqrt(limit)
    for prime in ORDERED['prime_sieve'](root.bit_length()):
        if prime > root:
            break
        if prime in occupied:
            continue
        exponent = floors.get(prime, 2)
        step = 2 if prime % 4 == 3 else 1
        exponent += exponent % step
        value = prime**exponent
        while value <= limit:
            if value > last:
                yield prime, value
            value *= prime**step


def bound_prefix_product(target, width, depth, caps, floors):
    visits = largest_product = 0

    def visit(remaining, rows, left, last, prefix, occupied, available):
        nonlocal visits, largest_product
        limit = next_row_bound(remaining, rows)
        limit -= (limit - 1) % 4
        if limit <= last:
            return
        if left == 0:
            visits += 1
            largest_product = max(largest_product, prefix * limit)
            return
        for prime, value in repeated_powers(limit, last, occupied, floors):
            rest = remaining / ABUNDANCE(value)
            if rest <= 1:
                continue
            successor = (value + 1) // 2
            child = available.copy()
            for fixed_prime, capacity in available.items():
                if successor % fixed_prime**(capacity + 1) == 0:
                    break
                while successor % fixed_prime == 0:
                    child[fixed_prime] -= 1
                    successor //= fixed_prime
            else:
                visit(rest, rows - 1, left - 1, value, prefix * value, occupied | {prime}, child)

    visit(target, width, depth, 1, 1, caps.keys(), caps)
    return visits, largest_product


def largest_row_bound(target, width, depth, caps, floors):
    visits, prefix = bound_prefix_product(target, width, depth, caps, floors)
    numerator, denominator = target.as_integer_ratio()
    assert numerator % 2**(width + 1) == 2**width and denominator % 2 == 1
    assert 0 < depth + 1 < width and visits > 0
    for count in range(depth + 1, width):
        limit = (width - count) * numerator * prefix // 2**count - 1
        limit -= (limit - 1) % 4
        prefix *= limit
    return visits, limit


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    cases = (
        ((5, 17), {5: 1, 17: 1}, {3: 6, 7: 4, 11: 4, 13: 3}, 5,
         ((641, 40_636, 15_165), (205441, 37_252, 3609))),
        ((13, 29), {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}, {5: 7, 17: 3, 19: 4}, 4,
         ((641, 310_710, 4151), (205441, 164_418, 986))),
    )
    for pair, fixed, floors, depth, stages in cases:
        for seed, expected_count, exponent in stages:
            frozen = fixed if seed == 641 else fixed | {641: 2}
            incoming = ORDERED['TWO_SIMPLE']['incoming_for'](frozen, FACTOR)
            caps = {p: e - incoming[p] for p, e in frozen.items()}
            assert all(cap >= 0 for cap in caps.values())
            target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in frozen.items())
            count, largest = largest_row_bound(target, 19 - len(frozen), depth, caps, floors)
            assert count == expected_count, (pair, seed, count)
            assert seed**exponent <= largest < seed**(exponent + 1), (pair, seed, exponent)
            print(f'Pair {pair}, base {seed}: exponent at most {exponent:,} after {count:,} prefixes.', flush=True)


if __name__ == '__main__':
    verify()
