#!/usr/bin/env python3
"""Ordered abundance certificates for the simple pair (13, 61)."""

from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
BRANCH = SOURCE['ORDERED']['branch']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
INCOMING = THIRTEEN['TWO_SIMPLE']['incoming_for']


def verify_prefix():
    limit = THIRTEEN['TABLE_LIMIT']
    primes = tuple(p for p in range(3, limit, 2) if FACTOR(p) == {p: 1})
    fixed, floors = THIRTEEN['propagate'](61, primes, FACTOR)
    assert (fixed, floors) == ({13: 1, 61: 1, 3: 2}, {})
    incoming = INCOMING(fixed, FACTOR)
    assert incoming[5] == 1
    target = THIRTEEN['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    modulus = prod(p for p in (3, 5, 13) if p in fixed and incoming[p] == fixed[p])
    assert THIRTEEN['remaining_upper'](19 - len(fixed), primes, incoming, fixed, {5: 4}, modulus) < target
    assert BRANCH(fixed | {5: 3}, floors, FACTOR, THIRTEEN['first_exponent']) == (15, 1134)
    fixed |= {5: 2}
    incoming = INCOMING(fixed, FACTOR)
    assert (incoming[7], incoming[31], incoming[641]) == (1, 1, 2)
    assert INCOMING(fixed | {7: 2}, FACTOR)[5] > fixed[5]
    assert INCOMING(fixed | {641: 3}, FACTOR)[13] > fixed[13]
    return fixed, {7: 4}


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    fixed, floors = verify_prefix()
    first_exponent = THIRTEEN['first_exponent']
    result = BRANCH(fixed | {641: 6}, floors, FACTOR, first_exponent)
    assert result == (10_857, 58_846_523_631), result
    for divisor, minimum, expected in (
        (1, 5, (58_979, 1_236_331_543_540)),
        (2, 10, (83_338, 18_739_439_528_620)),
        (4, 4, (10_860, 65_448_984_280)),
        (8, 8, (7_119, 30_096_722_950)),
        (16, 16, (648, 64_495_410)),
        (32, 32, (10_857, 44_134_883_363)),
    ):
        result = BRANCH(fixed, floors, FACTOR, first_exponent, relaxed_row=(641, minimum),
                        known_successor=SOURCE['known_successor'](divisor))
        assert result == expected, (divisor, result)
        print(f'Excluded the relaxed odd multiples of {divisor} from {minimum} in {result[0]:,} states.',
              flush=True)

    modulus = 128
    minimum = 64
    floor = 880_691_201_959_815
    incoming = INCOMING(fixed, FACTOR)
    assert all(p % modulus != 1 for p in fixed.keys() | {7, 31})
    assert all(incoming[p] > 0 for p in (7, 31, 641))
    recipient_capacity = 19 - len(fixed) - 3
    assert recipient_capacity == 12
    assert 2 * (floor - 1)**recipient_capacity < 641**minimum + 1 <= 2 * floor**recipient_capacity
    result = BRANCH(fixed, floors, FACTOR, first_exponent, relaxed_row=(641, minimum),
                    anonymous_row=(floor, modulus))
    assert result == (107_985, 831_697_172_729_921), result
    print(f'Excluded every multiple of 64 in {result[0]:,} states.', flush=True)

    result = BRANCH(fixed | {641: 2}, floors, FACTOR, first_exponent)
    assert result == (181_099, 123_297_546_508_377), result
    print(f'Excluded exponent 2 in {result[0]:,} states. Pair (13, 61) is impossible.', flush=True)


if __name__ == '__main__':
    verify()
