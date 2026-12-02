"""Exclude the simple pair (13, 41) at input 641 squared."""

from collections import Counter
from functools import cache
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
ORDERED = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-seventeen.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
KNOWN_SUCCESSORS = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
FACTORS = cache(run_path(str(DIRECTORY / 'erdos1052-small-binary-transfer.py'))['factor_counts'])
INCOMING = ORDERED['TWO_SIMPLE']['incoming_for']
FIRST_EXPONENT = THIRTEEN['first_exponent']
BRANCH = ORDERED['branch']
SEED = 641


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    primes = tuple(prime for prime in range(3, THIRTEEN['TABLE_LIMIT'], 2)
                   if FACTORS(prime) == {prime: 1})
    fixed, floors = THIRTEEN['propagate'](41, primes, FACTORS)
    assert (fixed, floors) == ({13: 1, 41: 1, 3: 2}, {})
    assert INCOMING(fixed, FACTORS)[5] == 1
    assert INCOMING(fixed | {5: 3}, FACTORS)[3] > fixed[3]
    for exponent, expected in ((4, (33, 2190)), (5, (40, 1664))):
        assert BRANCH(fixed | {5: exponent}, floors, FACTORS, FIRST_EXPONENT) == expected
    assert BRANCH(fixed, floors, FACTORS, FIRST_EXPONENT, relaxed_row=(5, 6)) == (74, 63_004)
    fixed |= {5: 2}

    incoming = INCOMING(fixed, FACTORS)
    assert incoming == Counter({SEED: 2, 7: 2, 3: 1, 5: 1, 13: 1})
    assert INCOMING(fixed | {7: 2}, FACTORS)[5] > fixed[5]
    assert INCOMING(fixed | {SEED: 3}, FACTORS)[3] > fixed[3]
    floors = {7: 4}
    print('Pair (13, 41) requires 3 squared, 5 squared and an exponent divisible by four on 7.', flush=True)

    exact = BRANCH(fixed | {SEED: 2}, floors, FACTORS, FIRST_EXPONENT)
    assert exact == (139_549, 116_037_464_074_052), exact
    print(f'Exponent 2 on 641: rejected in {exact[0]:,} states.', flush=True)

    # Each row treats all exponents of the form divisor times an odd integer.
    cases = (
        (1, 5, (112_625, 28_645_384_610_829)),
        (2, 6, (121_448, 31_845_884_431_786)),
        (4, 4, (19_448, 215_861_258_296)),
        (8, 8, (11_733, 79_217_082_411)),
        (16, 16, (1_446, 257_011_062)),
        (32, 32, (19_443, 79_217_082_411)),
    )
    for divisor, minimum, expected in cases:
        supplied = KNOWN_SUCCESSORS['known_successor'](divisor)
        result = BRANCH(fixed, floors, FACTORS, FIRST_EXPONENT,
                        relaxed_row=(SEED, minimum), known_successor=supplied)
        assert result == expected, (divisor, result)
        print(f'Odd part times {divisor}, exponent at least {minimum}: '
              f'rejected in {result[0]:,} states.', flush=True)

    # Each factor of the odd successor has order divisible by 128.
    # At most fourteen rows other than 641 and the four fixed rows receive it.
    minimum_value = 6_454_295_567_028
    assert all(prime % 128 != 1 for prime in fixed)
    assert 2 * (minimum_value - 1)**14 < SEED**64 + 1 <= 2 * minimum_value**14
    result = BRANCH(fixed, floors, FACTORS, FIRST_EXPONENT,
                    relaxed_row=(SEED, 64), anonymous_row=(minimum_value, 128))
    assert result == (197_621, 1_678_130_363_329_339), result
    print(f'Exponent divisible by 64: rejected in {result[0]:,} states. Pair (13, 41) is excluded.',
          flush=True)


if __name__ == '__main__':
    verify()
