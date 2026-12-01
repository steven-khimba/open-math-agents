"""Exclude 5^4 in the Fermat pair with simple rows (13, 29)."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
ORDERED = SOURCE['ORDERED']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
SEED = 641


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    primes = tuple(p for p in range(3, THIRTEEN['TABLE_LIMIT'], 2) if FACTOR(p) == {p: 1})
    fixed, floors = THIRTEEN['propagate'](29, primes, FACTOR)
    assert fixed == {13: 1, 29: 1, 3: 2, 7: 2}
    fixed = fixed | {5: 4}
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    assert incoming[5] == fixed[5]
    assert THIRTEEN['remaining_upper'](19 - len(fixed), primes, incoming, fixed,
                                       floors | {11: 3}, 5) < target
    fixed = fixed | {11: 2}
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    assert {p: e for p, e in incoming.items() if p not in fixed} == {61: 1, 313: 1, SEED: 2}
    assert target / ABUNDANCE(11**2) == Fraction(7_847_583_744, 7_844_950_933)

    search = ORDERED['branch']
    first = THIRTEEN['first_exponent']
    result = search(fixed | {SEED: 2}, {}, FACTOR, first)
    assert result == (28_782, 2_668_425_432_284), result
    assert incoming[3] + FACTOR((SEED**3 + 1) // 2)[3] > fixed[3]

    classes = ((1, 5, (18_843, 1_844_408_698_557)),
               (2, 6, (18_466, 1_838_152_643_998)),
               (4, 4, (2_974, 26_959_797_553)),
               (8, 8, (1_776, 3_009_464_528)),
               (16, 16, (217, 57_231_736)),
               (32, 32, (2_974, 20_798_834_015)))
    for divisor, minimum, expected in classes:
        supply = SOURCE['known_successor'](divisor)
        result = search(fixed, {}, FACTOR, first, relaxed_row=(SEED, minimum), known_successor=supply)
        assert result == expected, (divisor, result)
        print(f'Excluded odd multiples of {divisor} from exponent {minimum} in {result[0]:,} states.', flush=True)

    # An exponent divisible by 64 can only send to bases 1 modulo 128.
    # Neither the fixed bases nor 61 or 313 qualify, and 641 cannot self-supply.
    assert all(p % 128 != 1 for p in fixed.keys() | {61, 313})
    minimum_value = 858_595_067_816_644_669
    assert 2 * (minimum_value - 1)**10 < SEED**64 + 1
    result = search(fixed, {}, FACTOR, first,
                    relaxed_row=(SEED, 64), anonymous_row=(minimum_value, 128))
    assert result == (26_318, 4_167_852_659_283), result
    print('The remaining multiples of 64 fail in 26,318 states. The pair (13, 29) excludes 5^4.')


if __name__ == '__main__':
    verify()
