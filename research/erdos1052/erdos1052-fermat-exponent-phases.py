#!/usr/bin/env python3
"""Replay the remaining Fermat exclusions with known successor factors."""

from functools import cache
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))


def verify_large_odd_layer():
    # The verified height bound and the exclusions at valuations 3, 4 and 5
    # leave only valuation 2 when 4 divides e and its odd part has a large factor.
    exponent_limit = 4151
    assert 4151 < 64 * 109
    orders = []
    for divisor in range(1, exponent_limit // 4 + 1, 2):
        parts = SOURCE['FACTOR'](divisor)
        if any(prime >= 109 or prime**exponent >= 163 for prime, exponent in parts.items()):
            orders.append((8 * divisor, tuple(parts)))
    assert len(orders) == 226

    @cache
    def eligible(prime):
        return any((prime - 1) % order == 0 and pow(641, order // 2, prime) == prime - 1
                   and all(pow(641, order // divisor, prime) != 1 for divisor in divisors)
                   for order, divisors in orders)

    baseline = SOURCE['known_successor'](4)
    assert all(not eligible(prime) for prime in baseline)
    result = SOURCE['ORDERED']['branch'](
        {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}, {5: 7, 17: 3, 19: 4}, SOURCE['FACTOR'],
        THIRTEEN['first_exponent'], relaxed_row=(641, 436), known_successor=baseline,
        anonymous_row=(641**39, 8), anonymous_minimum_prime=873, visible_parity=True,
        anonymous_prime_filter=eligible,
    )
    assert result == (40_016, 12_579_564_911_677), result
    print('Pair (13, 29): large odd factors excluded when 4 divides the exponent on 641.', flush=True)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    cases = (
        ((5, 17), {5: 1, 17: 1}, {3: 5, 7: 3, 11: 3, 13: 3},
         ((16, (27_149, 519_264_184_556)),)),
        ((13, 29), {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}, {5: 7, 17: 3, 19: 4},
         ((8, (246_050, 36_539_258_835_084)), (16, (3859, 28_240_584_784)),
          (32, (314_527, 36_538_995_780_942)))),
    )
    for pair, fixed, floors, phases in cases:
        for divisor, expected in phases:
            result = SOURCE['ORDERED']['branch'](
                fixed, floors, SOURCE['FACTOR'], THIRTEEN['first_exponent'], relaxed_row=(641, divisor),
                known_successor=SOURCE['known_successor'](divisor),
            )
            assert result == expected, (pair, divisor, result)
            print(f'Pair {pair}: odd multiples of {divisor} on 641 excluded in {result[0]:,} states.', flush=True)
    verify_large_odd_layer()


if __name__ == '__main__':
    verify()
