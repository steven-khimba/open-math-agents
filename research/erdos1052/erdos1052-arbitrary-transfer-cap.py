"""Certify binary abundance caps when specified primes are repeated."""

from fractions import Fraction
from math import gcd, prod


SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
CASES = (
    (3, 2, Fraction(1639, 1000)),
    (3, 3, Fraction(3673, 2000)),
    (15, 2, Fraction(143, 100)),
    (15, 3, Fraction(81, 50)),
    (105, 2, Fraction(123, 100)),
    (105, 3, Fraction(7, 5)),
)


def verify(repeated, terminal_cap, target, child_sets):
    stack = [((), 0, Fraction(1), 2, 1)]
    visited = 0
    greatest_horizon = 0
    while stack:
        roots, leaves, abundance, last, simple_product = stack.pop()
        visited += 1
        if abundance >= target:
            raise AssertionError(f'Abundance cap reached at {last}: {abundance}')
        paths = len(roots) + terminal_cap - leaves
        ratio = target / abundance
        horizon = 2 + int(4 * paths / (ratio - 1))
        greatest_horizon = max(greatest_horizon, horizon)
        assert abundance * Fraction(horizon + 1, horizon - 1)**paths < target
        for children, retained in child_sets(roots, leaves < terminal_cap):
            stride = 2 * prod(children)
            first = stride * ((last + 1) // stride + 1) - 1
            for p in range(first, horizon + 1, stride):
                if ratio.denominator * (p + 1)**paths < ratio.numerator * (p - 1)**paths:
                    break
                if (gcd(p, repeated) != 1
                        or gcd((p + 1) // stride, simple_product) != 1
                        or any(p != q and p % q == 0 for q in SMALL_PRIMES)
                        or pow(2, p - 1, p) != 1):
                    continue
                weight = abundance * Fraction(p + 1, p)
                stack.append(((*retained, p), leaves + (not children), weight, p,
                              simple_product * p))
    return visited, greatest_horizon


def main():
    from pathlib import Path
    from runpy import run_path

    child_sets = run_path(str(Path(__file__).with_name('erdos1052-bounded-terminal-transfer.py')))[
        'child_sets'
    ]
    for repeated, terminals, target in CASES:
        states, horizon = verify(repeated, terminals, target, child_sets)
        print(f'{repeated=} {terminals=}: abundance below {target}, {states} states, horizon {horizon:,}')


if __name__ == '__main__':
    main()
