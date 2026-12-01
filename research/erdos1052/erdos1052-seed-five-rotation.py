"""Constrain low residues of three seed-five roots with one charge."""

from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
WEIGHTED = run_path(str(DIRECTORY / 'erdos1052-three-charged-prefix.py'))
Arm = WEIGHTED['Arm']
PRIMES = WEIGHTED['PRIMES']
NONZERO = WEIGHTED['NONZERO']
extend = WEIGHTED['extend']
endpoint_mask = WEIGHTED['endpoint_mask']
UNIT_ENDING = extend(Arm(1, 0, NONZERO, 1), 1, 1)
TWO_UNITS = extend(UNIT_ENDING, 2, 1)
THREE_UNITS = extend(TWO_UNITS, 3, 1)
CHARGED_AT_THREE = extend(UNIT_ENDING, 3, 5)
CHARGED_AT_FOUR = extend(TWO_UNITS, 4, 5)
LOW_AT_FOUR = extend(UNIT_ENDING, 4, 1)


def pair_with_frozen_shift(frozen_shift, first_arm, second_arm, start, precision):
    seed = 5 * frozen_shift
    states = {tuple(sorted((first_arm, second_arm)))}
    peak = 1
    for position in range(start, precision):
        after = set()
        for left, right in states:
            available = left.multiplier * right.multiplier == 1
            parity = ((seed * left.shift * right.shift + 1) >> position) & 1
            for first in (0, 1):
                bits = (first, parity ^ first)
                options = []
                for arm, marked in zip((left, right), bits, strict=True):
                    if not marked:
                        options.append((arm,))
                        continue
                    steps = [extend(arm, position, 1)]
                    if available and (position > 22 or (position - arm.last_marker) % 2 == 0):
                        steps.append(extend(arm, position, 5))
                    options.append(tuple(step for step in steps if step is not None))
                for a, b in product(*options):
                    if a.multiplier * b.multiplier <= 5:
                        after.add(tuple(sorted((a, b))))
        states = after
        peak = max(peak, len(states))
        if not states:
            return position + 1, peak
    raise AssertionError('The pair adjacent to the frozen shift survived.')


def triple_with_fixed_charge(charged, first_pure, second_pure, start, precision):
    all_exponents, masks_by_prime = WEIGHTED['exponent_masks'](2)
    multiply_masks = WEIGHTED['multiply_masks']
    members = WEIGHTED['members']

    @lru_cache(maxsize=131072)
    def arm_conditions(arm):
        roots = tuple(endpoint_mask(arm, i, p) for i, p in enumerate(PRIMES))
        frozen = any(mask == 1 << (p - 1)
                     for p, mask in zip(PRIMES, arm.residue_masks, strict=True))
        return roots, frozen

    @lru_cache(maxsize=131072)
    def product_exponents(index, left, middle, right):
        prime = PRIMES[index]
        pair = multiply_masks(left, middle, prime)
        possible = multiply_masks(pair, right, prime)
        result = 0
        for residue in members(possible):
            result |= masks_by_prime[index].get(residue, 0)
        return result

    def compatible(arms):
        conditions = tuple(map(arm_conditions, arms))
        if sum(frozen for _, frozen in conditions) >= 2:
            return False
        exponents = all_exponents
        for index, full in enumerate(NONZERO):
            roots = sorted(masks[index] for masks, _ in conditions)
            if not roots[0]:
                return False
            if full in roots:
                continue
            exponents &= product_exponents(index, *roots)
            if not exponents:
                return False
        return True

    states = {(charged, *sorted((first_pure, second_pure)))}
    peak = 1
    for position in range(start, precision):
        advances = {}
        candidates = set()
        for arms in states:
            for arm in arms:
                if arm not in advances:
                    advances[arm] = extend(arm, position, 1)
            left, middle, right = (arm.shift for arm in arms)
            parity = ((5 * left * middle * right + 1) >> position) & 1
            for i, j in product((0, 1), repeat=2):
                bits = (i, j, parity ^ i ^ j)
                a, b, c = (advances[arm] if marked else arm
                           for arm, marked in zip(arms, bits, strict=True))
                if a is not None and b is not None and c is not None:
                    candidates.add((a, *sorted((b, c))))
        states = {candidate for candidate in candidates if compatible(candidate)}
        peak = max(peak, len(states))
        if not states:
            return position + 1, peak
    raise AssertionError('The triple with a fixed charge survived.')


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    for frozen, x, y, start, precision, peak in (
            (11, UNIT_ENDING, UNIT_ENDING, 4, 45, 68),
            (11, TWO_UNITS, THREE_UNITS, 4, 43, 46),
            (23, UNIT_ENDING, CHARGED_AT_FOUR, 5, 47, 42),
            (23, LOW_AT_FOUR, TWO_UNITS, 5, 47, 73)):
        assert pair_with_frozen_shift(frozen, x, y, start, precision) == (precision, peak)
        print(f'Frozen shift {frozen}, prefixes {x.shift}/{y.shift}: '
              f'rejected at {precision} bits (peak {peak:,} states).', flush=True)
    for charged, x, y, start, precision, peak in (
            (CHARGED_AT_THREE, UNIT_ENDING, UNIT_ENDING, 4, 148, 19192),
            (CHARGED_AT_THREE, TWO_UNITS, THREE_UNITS, 4, 129, 2908),
            (CHARGED_AT_FOUR, LOW_AT_FOUR, TWO_UNITS, 5, 142, 20445)):
        assert triple_with_fixed_charge(charged, x, y, start, precision) == (precision, peak)
        print(f'Charged prefix {charged.shift}, other prefixes {x.shift}/{y.shift}: '
              f'rejected at {precision} bits (peak {peak:,} states).', flush=True)


if __name__ == '__main__':
    verify()
