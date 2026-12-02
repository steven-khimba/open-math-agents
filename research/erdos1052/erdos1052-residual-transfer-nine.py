"""Certify transfer-nine and related exclusions by residual abundance caps."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import isqrt, prod


def valuation_two(value):
    return (value & -value).bit_length() - 1


def odd_factorisation(value):
    factors = []
    divisor = 3
    while divisor * divisor <= value:
        exponent = 0
        while value % divisor == 0:
            value //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor += 2
    if value > 1:
        factors.append((value, 1))
    return factors


def prime_table(cheap_count):
    primes = []
    found = 0
    candidate = 3
    while found < cheap_count:
        if all(candidate % divisor for divisor in range(3, isqrt(candidate) + 1, 2)):
            primes.append(candidate)
            found += int(candidate % 4 == 1)
        candidate += 2
    return primes


def include_base(weights, options, optional):
    updated = list(weights) if optional else [Fraction(0)] * len(weights)
    for spent, abundance in enumerate(weights):
        if not abundance:
            continue
        for cost, factor in options:
            end = spent + cost
            if end < len(weights):
                updated[end] = max(updated[end], abundance * factor)
    return tuple(updated)


def abundance_cap(maximum_transfer):
    primes = prime_table(2 * maximum_transfer.bit_length())

    @cache
    def optional_weights(width, reserved):
        weights = (Fraction(1),) + (Fraction(0),) * width
        if width == 0:
            return weights
        cheap = 0
        for prime in primes:
            if prime in reserved:
                continue
            options = [(valuation_two(prime+1), Fraction(prime+1, prime))]
            if prime % 4 == 3:
                square = prime**2
                options.append((1, Fraction(square+1, square)))
            weights = include_base(weights, options, optional=True)
            cheap += int(prime % 4 == 1)
            if cheap == width:
                break
        assert cheap == width
        return weights

    def upper(transfer):
        factors = odd_factorisation(transfer)
        width = transfer.bit_length() - len(factors)
        weights = optional_weights(width, tuple(prime for prime, _ in factors))
        for prime, exponent in factors:
            minimum = max(2, exponent)
            if prime % 4 == 1:
                value = prime**minimum
                options = [(0, Fraction(value+1, value))]
            else:
                even = prime**(minimum + minimum % 2)
                odd = prime**(minimum + 1 - minimum % 2)
                options = [(0, Fraction(even+1, even)),
                           (valuation_two(prime+1)-1, Fraction(odd+1, odd))]
            weights = include_base(weights, options, optional=False)
        return max(weights)

    return upper


def residual_target(transfer):
    return Fraction(1 << transfer.bit_length(), transfer)


def verify(list_exclusions):
    transfer_nine_cap = prod(Fraction(value+1, value) for value in (9, 5, 7, 11))
    assert transfer_nine_cap == Fraction(128, 77) < residual_target(9)
    upper = abundance_cap(10_000)
    assert upper(9) == Fraction(336, 221)
    assert upper(2187) == Fraction(3952640, 2127411) < residual_target(2187)
    excluded = [transfer for transfer in range(115, 10_001, 2)
                if upper(transfer) < residual_target(transfer)]
    assert len(excluded) == 148 and sum(transfer <= 2000 for transfer in excluded) == 43
    print('Transfers 9 and 2187 are excluded by their residual abundance caps.')
    print(f'Residual abundance alone excludes {len(excluded)} odd transfers in 115..10000.')
    if list_exclusions:
        print(', '.join(map(str, excluded)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='print each excluded transfer')
    verify(parser.parse_args().list)
