#!/usr/bin/env python3
"""Reduce the source of the surviving simple pair (5, 17)."""

from collections import Counter
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
FIVE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-five.py'))
THIRTEEN = FIVE['THIRTEEN']
SOURCE = FIVE['SOURCE']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
FIRST_RETURN = SOURCE['FIRST_RETURN']
FLOORS = {7: 3, 11: 3, 13: 3}
SEED = 641
TARGET = Fraction(11_141_120, 11_093_787)
FULL_INPUT = 27 * SEED**2
EXTERIOR = 5 * 17


def first_exponent(prime, exponent):
    return THIRTEEN['first_exponent'](prime, exponent, 1)


def no_three_exponent(prime, exponent):
    return THIRTEEN['first_exponent'](prime, exponent, 3)


def windows(width, inputs):
    caps = {5: 1, 17: 1}
    return (out for out in SOURCE['output_windows'](inputs, width, TARGET, caps)
            if gcd(out, inputs) == 1)


def totals(replays):
    results = tuple(replays)
    return len(results), sum(visits for visits, _ in results), max((bound for _, bound in results), default=0)


def verify_inputs():
    FIVE['verify']()
    fixed = {5: 1, 17: 1}
    incoming = THIRTEEN['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    assert incoming == {3: 3, SEED: 2}
    assert THIRTEEN['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items()) == TARGET
    assert all(not tuple(windows(width, seeds)) for seeds in (1, 27) for width in range(1, 18))
    assert FIRST_RETURN == 487**2 and FIRST_RETURN % SEED == SEED - 1
    for value in range(2 * SEED - 1, FIRST_RETURN, 2 * SEED):
        if value % 4 == 1:
            powers = FACTOR(value)
            assert len(powers) != 1 or next(iter(powers.values())) == 1
    assert tuple(e for e in range(640) if pow(3, e, SEED) == SEED - 1) == (320,)
    assert pow(3, 640, SEED) == 1
    assert (3**10 + 1) % (2 * 5**2) == 0
    assert (pow(3, 136, 2 * 17**2) + 1) % (2 * 17**2) == 0
    for base in (3, SEED):
        assert pow(base, 16, 17) == 1
        assert tuple(e for e in range(16) if pow(base, e, 17) == 16) == (8,)
    assert (pow(3, 320, SEED**2) + 1) % SEED**2 == 285 * SEED


def verify_single_seed():
    # The first eligible numerator exceeding the input in a width-two source
    # with input 641² is 641²+3. A returning row cannot achieve that gap.
    assert SEED**2 % 8 == 1
    assert ABUNDANCE(SEED**3) * ABUNDANCE(FIRST_RETURN) < Fraction(SEED**2 + 3, SEED**2)
    expected = {
        3: (105, 241, 1_527_782), 4: (52, 211, 898_201), 5: (26, 274, 3_161_325),
        6: (13, 246, 2_405_617), 7: (7, 457, 3_071_101_019), 8: (3, 349, 281_650_439),
        9: (2, 3887, 2_661_956_186_701), 11: (1, 2816, 556_947_159_443),
    }
    for width in range(3, 18):
        result = totals(SOURCE['exclude_rows'](
            width, Counter({SEED: 2}), FACTOR(out), {3, 5, 17}, FLOORS | {SEED: 3}, (SEED, FIRST_RETURN),
            successor_coprime=1, least_exponent=first_exponent,
        ) for out in windows(width, SEED**2))
        assert result == expected.get(width, (0, 0, 0)), (width, result)
    print('A source omitting 3 is the singleton with value 641 squared.', flush=True)


def verify_joint_source():
    # At width two the row at 3 must supply 641, so its exponent is at least 320.
    assert ABUNDANCE(3**320) * ABUNDANCE(SEED**3) < Fraction(FULL_INPUT + 1, FULL_INPUT)
    # At width three, either the row at 3 returns 641 or the third row does.
    third_minimum = min(7**4, 11**4, 13**3, 19**2)
    assert third_minimum == 361
    triple_cap = ABUNDANCE(SEED**3) * max(
        ABUNDANCE(3**320) * ABUNDANCE(third_minimum), ABUNDANCE(3**6) * ABUNDANCE(FIRST_RETURN))
    expected = {
        3: (1221, 1330, 766_202), 4: (943, 3196, 14_674_432), 5: (472, 2825, 1_186_028_870),
        6: (235, 4025, 5_321_110_195), 7: (116, 4418, 1_089_079_551),
        8: (60, 7376, 6_186_600_230), 9: (29, 6210, 2_064_168_541),
    }
    for width, wanted in expected.items():
        outputs = (out for out in windows(width, FULL_INPUT)
                   if width != 3 or Fraction(8 * out, FULL_INPUT) <= triple_cap)
        result = totals(SOURCE['exclude_rows'](
            width, Counter({3: 3, SEED: 2}), FACTOR(out), {5, 17}, FLOORS | {3: 5, SEED: 3},
            (SEED, FIRST_RETURN), successor_coprime=1, least_exponent=first_exponent,
        ) for out in outputs)
        assert result == wanted, (width, result)

    expected_complements = {
        10: (16, 2574, 8_768_262_066), 11: (7, 238, 2_140_062), 12: (4, 76, 291_220),
        13: (2, 7, 31_072), 14: (1, 1, 1053), 15: (0, 0, 0), 16: (0, 0, 0),
    }
    for width, wanted in expected_complements.items():
        def replay(out):
            fixed_output = gcd(out, EXTERIOR)
            return SOURCE['exclude_rows'](
                17 - width, FACTOR(out // fixed_output), FACTOR(EXTERIOR // fixed_output),
                {3, 5, 17, SEED}, FLOORS, successor_coprime=3, least_exponent=no_three_exponent,
            )

        result = totals(replay(out) for out in windows(width, FULL_INPUT))
        assert result == wanted, (width, result)
    assert tuple(windows(17, FULL_INPUT)) == (EXTERIOR,)
    print('A source containing 3 and 641 must contain all 17 remaining rows.', flush=True)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    verify_inputs()
    verify_single_seed()
    verify_joint_source()


if __name__ == '__main__':
    verify()
