"""Verify abundance gaps for forests with forks and uncapped repeated output."""

from fractions import Fraction
from functools import partial
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path


EDGE = 2 - Fraction(1, 1 << 52)
EDGE_COUNTS = (
    (3, 4, 248), (5, 3, 846), (7, 3, 68), (11, 4, 2748), (13, 4, 4828),
    (17, 4, 3738), (19, 5, 39281), (23, 5, 14747), (29, 4, 717),
    (31, 5, 1928), (37, 5, 2698), (41, 4, 767), (43, 5, 2099),
    (47, 6, 6290), (53, 5, 4973), (59, 5, 1327), (61, 5, 1686),
    (97, 6, 11105), (641, 6, 667),
)


def smooth_numbers(support, limit):
    if not support:
        if limit >= 1:
            yield 1
        return
    prime, *rest = support
    power = 1
    while power <= limit:
        for extra in smooth_numbers(rest, limit // power):
            yield power * extra
        power *= prime


def next_rows(roots, _charge, cutoff, horizon, *, support, next_vertices, could_be_prime):
    for prime, children in next_vertices(roots, cutoff, horizon):
        if prime not in support:
            yield prime, children, None

    for count in range(len(roots) + 1):
        for children in combinations(roots, count):
            child_product = prod(children)
            for multiplier in smooth_numbers(support, (horizon + 1) // (2 * child_product)):
                if multiplier == 1:
                    continue
                odd_part = child_product * multiplier
                twos = max(1, ((cutoff + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    prime = successor - 1
                    if prime not in support and could_be_prime(prime):
                        yield prime, children, None
                    successor *= 2


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    assert Fraction(19, 10) * Fraction(1001, 1000)**7 < Fraction(48, 25)
    directory = Path(__file__).parent
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    charged = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))
    search = run_path(str(directory / 'erdos1052-five-power-unary-gaps.py'))

    single_cases = (
        (3, 4, Fraction(99, 50), Fraction(2), 366),
        (5, 3, Fraction(997, 500), Fraction(1999, 1000), 84),
        *((base, cap, EDGE, Fraction(2), count) for base, cap, count in EDGE_COUNTS),
    )
    for base, cap, lower, upper, expected in single_cases:
        count = search['forest_gap'](
            lower, upper, None, charged['next_with_charge'], helpers['next_vertices'],
            helpers['could_be_prime'], base=base, terminal_cap=cap, allow_forks=True,
        )
        assert count == expected, (base, cap, lower, upper, count)
        print(f'{base}, {cap} terminals, [{lower}, {upper}): {count:,} states.', flush=True)

    composite_cases = (
        ((3, 5), 6, Fraction(19, 10), 1918),
        ((3, 7), 5, Fraction(19, 10), 557),
        ((3, 5, 7), 7, Fraction(19, 10), 759),
        ((3, 5, 17), 7, Fraction(19, 10), 4474),
        ((3, 5, 641), 6, Fraction(19, 10), 1918),
        ((5, 7), 5, Fraction(39, 20), 228),
        ((3, 17), 4, Fraction(39, 20), 250),
        ((17, 641), 4, EDGE, 6818),
    )
    for support, cap, lower, expected in composite_cases:
        candidates = partial(next_rows, support=support, next_vertices=helpers['next_vertices'],
                             could_be_prime=helpers['could_be_prime'])
        count = search['bounded_forest_gap'](
            lower, Fraction(2), None, candidates, omit_three=(3 in support),
            terminal_cap=cap, allow_forks=True,
        )
        assert count == expected, (support, cap, lower, count)
        print(f'{support}, {cap} terminals, [{lower}, 2): {count:,} states.', flush=True)


if __name__ == '__main__':
    verify()
