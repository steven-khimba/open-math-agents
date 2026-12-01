"""Certify the first 22 reverse markers of odd-cost charges at seed 5."""

from functools import cache
from fractions import Fraction
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
COUPLED = run_path(str(DIRECTORY / 'erdos1052-three-root-coupled.py'))
CHARGED = run_path(str(DIRECTORY / 'erdos1052-charged-two-root-prefix.py'))
preceding = COUPLED['preceding']
MASKS = tuple((1 << prime) - 2 for prime in COUPLED['PRIMES'])
FIRST = (3, 1, preceding(MASKS, 1))
COUNTS = (1, 1, 1, 3, 4, 8, 11, 18, 25, 38, 53, 77, 107, 152,
          211, 294, 404, 554, 756, 1033, 1401, 1899)
DEPTHS = (30, 15, 27, 71, 40, 36, 37, 56, 48, 51, 49, 69, 58, 51,
          58, 60, 54, 78, 66, 69, 63, 62)
VISIBLE_GAPS = ((2, 24, 86, 2717973), (3, 40, 18101, 117422917180949),
                (4, 40, 7823, 509991842947))


@cache
def exclude_pair(weighted_shift):
    seed = 5 * weighted_shift
    assert (seed * 9 + 1) % 4 == 0
    paths = {(FIRST, FIRST)}
    for position in range(2, 78):
        after = set()
        for left, right in paths:
            a, ai, am = left
            b, bi, bm = right
            parity = ((seed * a * b + 1) >> position) & 1
            for i in (0, 1):
                j = parity ^ i
                left_masks = preceding(am, position - ai) if i else am
                right_masks = preceding(bm, position - bi) if j else bm
                if left_masks is not None and right_masks is not None:
                    updated_left = (a | (1 << position), position, left_masks) if i else left
                    updated_right = (b | (1 << position), position, right_masks) if j else right
                    after.add(tuple(sorted((updated_left, updated_right))))
        paths = after
        if not paths:
            return position + 1
    raise AssertionError(f'Unresolved weighted shift {weighted_shift}.')


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    assert exclude_pair(11) == DEPTHS[0]
    prefixes = {FIRST}
    for charge_position in range(2, len(COUNTS) + 1):
        shifts = {value + (5 << charge_position) for value, marker, _ in prefixes
                  if (charge_position - marker) % 2}
        assert len(shifts) == COUNTS[charge_position - 1]
        assert max(map(exclude_pair, shifts)) == DEPTHS[charge_position - 1]
        pure_extensions = set()
        for value, marker, masks in prefixes:
            earlier = preceding(masks, charge_position - marker)
            if earlier is not None:
                pure_extensions.add((value | (1 << charge_position), charge_position, earlier))
        prefixes.update(pure_extensions)
    print(f'Excluded {sum(COUNTS):,} odd-cost charge shifts through reverse position {len(COUNTS)}.')
    for budget, precision, peak in ((25, 96, 4878), (125, 110, 39150)):
        CHARGED['verify_case'](3, budget, precision, peak)
        print(f'Seed 3, odd step budget {budget}: rejected at {precision} bits (peak {peak:,} states).')
    verify_visible_gaps()


def verify_visible_gaps():
    helpers = run_path(str(DIRECTORY / 'erdos1052-pure-forest-gap.py'))
    verify_gap = run_path(str(DIRECTORY / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    for exponent, bits, states, horizon in VISIBLE_GAPS:
        transfer = 5**exponent
        target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        radius = Fraction(1, 1 << bits)
        result = verify_gap(target - radius, target, helpers['next_vertices'],
                            helpers['could_be_prime'], base=5, budget=exponent - 2)
        assert result == (states, horizon)
        print(f'Transfer {transfer}: rejected the remaining {exponent - 2} returns '
              f'in a gap of width 2^-{bits} ({states:,} states).', flush=True)


if __name__ == '__main__':
    verify()
