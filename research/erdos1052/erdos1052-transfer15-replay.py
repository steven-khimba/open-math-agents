"""Certify that binary transfer 15 is impossible at any residual width."""

from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
BOUNDED_CHILDREN = run_path(str(HERE / 'erdos1052-uncapped-terminal-tail.py'))['bounded_children']
COULD_BE_PRIME = run_path(str(HERE / 'erdos1052-pure-forest-gap.py'))['could_be_prime']
TRANSFER = 15
SHIFT = TRANSFER.bit_length() - 1
TARGET = Fraction(TRANSFER, 1 << SHIFT)
LOWER = TARGET - Fraction(1, 100)
DIVISORS = (1, 3, 5, 15)


def next_rows(roots, budget, cutoff, horizon):
    for child_product, children in BOUNDED_CHILDREN(roots, (horizon + 1) // 2):
        for charge in DIVISORS:
            if budget % charge:
                continue
            odd_part = child_product * charge
            power = max(1, ((cutoff + 1) // odd_part).bit_length())
            successor = odd_part << power
            while successor <= horizon + 1:
                prime = successor - 1
                if prime not in (3, 5) and COULD_BE_PRIME(prime):
                    yield prime, children, charge
                successor *= 2


def terminal_deficit(power, budget):
    charged_cap = sum(budget % prime == 0 for prime in (3, 5))
    return Fraction(4 + 2 * charged_cap, 1 << power)


def verify_gap():
    stack = [(3, Fraction(1), (), TRANSFER)]
    visited = greatest_horizon = greatest_roots = 0
    while stack:
        last, abundance, roots, budget = stack.pop()
        visited += 1
        assert visited <= 75 and abundance < LOWER, (visited, abundance, roots, budget)
        cutoff = max(last, int(abundance / (TARGET - abundance)))
        deficit = 1 - abundance / LOWER
        power = (cutoff + 1).bit_length()
        if Fraction(2 * len(roots), cutoff + 1) + terminal_deficit(power - 1, budget) < deficit:
            continue
        while Fraction(2 * len(roots), 1 << power) + terminal_deficit(power, budget) >= deficit:
            power += 1
        horizon = (1 << power) - 2
        greatest_horizon = max(greatest_horizon, horizon)
        greatest_roots = max(greatest_roots, len(roots))
        for prime, children, charge in next_rows(roots, budget, cutoff, horizon):
            updated = abundance * Fraction(prime + 1, prime)
            if updated < TARGET:
                remaining = tuple(child for child in roots if child not in children)
                stack.append((prime, updated, (*remaining, prime), budget // charge))
    assert (visited, greatest_horizon, greatest_roots) == (75, 126, 4)


@cache
def weight_two(n):
    if n == 1:
        return 0
    for divisor in range(2, isqrt(n) + 1):
        if n % divisor == 0:
            return weight_two(divisor) + weight_two(n // divisor)
    if n == 2:
        return 1
    return weight_two(n + 1)


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimisation')
    verify_gap()
    assert 100 * TARGET < 2**8 + 1
    offset = weight_two(TRANSFER) - SHIFT
    assert offset == 2
    for exponent in range(1, 8):
        weight = weight_two(2**exponent + 1)
        assert weight == exponent + 1 < exponent + offset
    print('D=15: uncapped gap verified in 75 states, a<=7, no Pratt candidates')


if __name__ == '__main__':
    main()
