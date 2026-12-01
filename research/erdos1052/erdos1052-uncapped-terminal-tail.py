"""Certify fixed-support abundance gaps with unrestricted forests and exponents."""

from fractions import Fraction
from functools import cache, partial
from math import comb
from pathlib import Path
from runpy import run_path


CASES = (
    ((7,), 1186, 1331, 253), ((17,), 1091, 1141, 54), ((47,), 1066, 1141, 8),
    ((97,), 1071, 1141, 13), ((257,), 1061, 1141, 19), ((641,), 1061, 1141, 7),
    ((7, 641), 1211, 1331, 57), ((17, 641), 1101, 1141, 16),
    ((47, 97), 1096, 1141, 6), ((257, 641), 1061, 1141, 20),
    ((17, 257, 641), 1101, 1141, 16), ((97, 257, 641), 1096, 1141, 3),
    ((7, 17, 257, 641), 1281, 1331, 42),
)


def remaining_terminal_deficit(size, power):
    # Sum 2 * binomial(j + size, size) / 2**j over all j >= power.
    return Fraction(4 * sum(comb(power + size, i) for i in range(size + 1)), 1 << power)


def bounded_children(roots, maximum, index=0, product=1, children=()):
    yield product, children
    for i in range(index, len(roots)):
        factor = roots[i]
        if product * factor > maximum:
            break
        yield from bounded_children(roots, maximum, i + 1, product * factor, (*children, factor))


def make_next_rows(support, smooth_numbers, could_be_prime, omitted=()):
    excluded = set(support).union(omitted)
    def next_rows(roots, cutoff, horizon):
        for product, children in bounded_children(roots, (horizon + 1) // 2):
            for multiplier in smooth_numbers(support, (horizon + 1) // (2 * product)):
                odd = product * multiplier
                power = max(1, ((cutoff + 1) // odd).bit_length())
                successor = odd << power
                while successor <= horizon + 1:
                    prime = successor - 1
                    if prime not in excluded and could_be_prime(prime):
                        yield prime, children
                    successor *= 2
    return next_rows


def make_terminal_deficit(support, next_rows):
    @cache
    def possible_terminals(power):
        return tuple(sorted(prime for prime, _ in next_rows((), 3, (1 << power) - 2)))

    @cache
    def terminal_deficit(power):
        end = max(31, power + 16)
        cutoff = (1 << power) - 2
        return sum((Fraction(2, prime + 1) for prime in possible_terminals(end) if prime > cutoff),
                   remaining_terminal_deficit(len(support), end))

    return terminal_deficit


def verify_gap(lower, upper, support, next_rows, terminal_deficit, *, omit_three=False,
               required_parents=()):
    stack = [(3, Fraction(1), ())]
    if not omit_three and 3 not in support and Fraction(4, 3) < upper:
        stack.append((3, Fraction(4, 3), (3,)))
    visited = 0
    parent_by_child = dict(required_parents)
    mandatory_rows = sorted(set(parent_by_child) | set(parent_by_child.values()))
    while stack:
        last, abundance, roots = stack.pop()
        visited += 1
        if abundance >= lower:
            return None

        cutoff = max(last, int(abundance / (upper - abundance)))
        next_mandatory = next((prime for prime in mandatory_rows if prime > last), None)
        if next_mandatory is not None and next_mandatory <= cutoff:
            continue
        deficit = 1 - abundance / lower
        power = (cutoff + 1).bit_length()
        if Fraction(2 * len(roots), cutoff + 1) + terminal_deficit(power - 1) < deficit:
            continue
        while Fraction(2 * len(roots), 1 << power) + terminal_deficit(power) >= deficit:
            power += 1
        horizon = (1 << power) - 2
        if next_mandatory is not None:
            horizon = min(horizon, next_mandatory)

        for prime, children in next_rows(roots, cutoff, horizon):
            if any((child in children) != (prime == parent)
                   for child, parent in parent_by_child.items()):
                continue
            new_abundance = abundance * Fraction(prime + 1, prime)
            if new_abundance < upper:
                remaining = tuple(child for child in roots if child not in children)
                stack.append((prime, new_abundance, (*remaining, prime)))
    return visited


def verifier():
    directory = Path(__file__).parent
    helper = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    smooth_numbers = run_path(str(directory / 'erdos1052-unbounded-return-forests.py'))['smooth_numbers']

    @cache
    def by_support(support, omitted=()):
        next_rows = make_next_rows(support, smooth_numbers, helper['could_be_prime'], omitted)
        terminal_deficit = make_terminal_deficit(support, next_rows)
        return partial(verify_gap, support=support, next_rows=next_rows,
                       terminal_deficit=terminal_deficit)

    return by_support


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    by_support = verifier()
    for support, left, right, expected in CASES:
        lower = Fraction(left, 1000)
        upper = Fraction(right, 1000)
        count = by_support(support)(lower, upper)
        assert count == expected, (support, lower, upper, count)
        assert lower / Fraction(11, 1000) < 128
        print(f'{support}, [{lower}, {upper}): {count:,} states.', flush=True)

    check_seven = by_support((7,))
    next_rows = check_seven.keywords['next_rows']
    terminal_deficit = check_seven.keywords['terminal_deficit']
    small_terminals = 1 + sum(1 for _ in next_rows((), 3, 4094))
    deficit = Fraction(small_terminals, 4096) + terminal_deficit(12) + Fraction(7, 3000)
    assert small_terminals == 8
    assert deficit < Fraction(1, 175)
    assert Fraction(1186, 1000) < Fraction(6, 5) * (1 - deficit)
    print('Extended support at 7 verified without a terminal cap.', flush=True)


if __name__ == '__main__':
    verify()
