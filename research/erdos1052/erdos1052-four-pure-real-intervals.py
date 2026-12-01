"""Exact real interval covers for four pure paths with bounded terminal anchors."""

from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import cache
from math import prod


BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


@cache
def possible_prime(value):
    """Use only necessary primality tests; accepting composites is harmless."""
    if value < 3 or value % 2 == 0:
        return False
    odd = value - 1
    twos = (odd & -odd).bit_length() - 1
    odd >>= twos
    for base in BASES:
        if value == base:
            return True
        if value % base == 0:
            return False
        residue = pow(base, odd, value)
        if residue in (1, value-1):
            continue
        for _ in range(twos-1):
            residue = residue*residue % value
            if residue == value-1:
                break
        else:
            return False
    return True


def prefix_bounds(anchor, precision, vertex_ids):
    """Return upper endpoints in units of 2^-precision and prefix vertex masks."""
    bounds = []

    def visit(value, cost, upper, used):
        bounds.append((upper, used))
        for gap in range(1, precision-cost+1):
            next_value = (value << gap) - 1
            if possible_prime(next_value):
                index = vertex_ids.setdefault(next_value, len(vertex_ids))
                next_cost = cost + gap
                visit(next_value, next_cost, upper - (1 << (precision-next_cost)),
                      used | (1 << index))

    visit(anchor, 0, anchor << precision, 0)
    return sorted(bounds)


class Pairs:
    def __init__(self, left, right):
        self.intervals = sorted(
            (x*y, (x-1)*(y-1), used_x | used_y)
            for index, (x, used_x) in enumerate(left)
            for y, used_y in (right[index:] if left is right else right)
            if not used_x & used_y
        )
        self.upper = [upper for upper, _, _ in self.intervals]
        self.max_width = left[-1][0] + right[-1][0] - 1

    def overlaps(self, other, numerator, denominator):
        for upper, lower, used in self.intervals:
            minimum = (numerator + denominator*upper - 1) // (denominator*upper)
            maximum = numerator // (denominator*lower) + other.max_width
            first = bisect_left(other.upper, minimum)
            last = bisect_right(other.upper, maximum)
            for _, other_lower, other_used in other.intervals[first:last]:
                if not used & other_used and lower*other_lower*denominator <= numerator:
                    return True
        return False


def anchor_exponents(total):
    for first in range(total//4 + 1):
        for second in range(first, (total-first)//3 + 1):
            for third in range(second, (total-first-second)//2 + 1):
                yield first, second, third, total-first-second-third


def verify_powers(prime, precision, maximum):
    vertices = {}
    anchors = [prime**j for j in range(maximum)]
    bounds = [prefix_bounds(anchor, precision, vertices) for anchor in anchors]

    @cache
    def paired(first, second):
        return Pairs(bounds[first], bounds[second])

    for exponent in range(1, maximum+1):
        total = prime**exponent
        mantissa_power = 1 << (total.bit_length()-1)
        target = mantissa_power << (4*precision)
        for i, j, k, l in anchor_exponents(exponent-1):
            values = tuple(anchors[index] for index in (i, j, k, l))
            norm_lower_times_16 = prod(max(1, 2*(value-1)) for value in values)
            if mantissa_power*16 < prime*norm_lower_times_16:
                continue
            assert not paired(i, j).overlaps(paired(k, l), target, prime), (prime, exponent, values)
    print(f'Terminal-only four-arm transfers {prime}^1 through {prime}^{maximum}: rejected growing families.')


def verify_same_anchor():
    precision = 24
    bounds = [(upper, 0) for upper, _ in prefix_bounds(3, precision, {})]
    pairs = Pairs(bounds, bounds)
    # The normalised product is between 2^4 and 3^4, so only 7 and 8
    # are possible for the exponent difference in the limit 2^c/5.
    for exponent_difference in (7, 8):
        assert not pairs.overlaps(pairs, 1 << (4*precision + exponent_difference), 5)
    print('Seed five, four anchors equal to three: rejected growing families.')


def verify_large_five_gaps():
    windows = (
        (22, Fraction(399, 200), Fraction(997, 500)),
        (98, 2 - Fraction(1, 2**53), 2 - Fraction(1, 2**52)),
    )
    for exponent, window_lower, gap_lower in windows:
        total = 5**exponent
        minimum_anchor = 5**((exponent-2)//4)
        assert window_lower * (1-Fraction(1, total)) * (1-Fraction(1, minimum_anchor)) > gap_lower
    print('Four-arm powers of five: verified both threshold estimates.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--max-power', type=int, default=36)
    args = parser.parse_args()
    if args.max_power < 1:
        parser.error('--max-power must be positive')
    verify_same_anchor()
    verify_large_five_gaps()
    for prime in (3, 5):
        verify_powers(prime, 34, args.max_power)
