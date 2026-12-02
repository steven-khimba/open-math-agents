"""Verify two or three Fermat seed roots with odd step product dividing 5."""

from functools import lru_cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
WEIGHTED = run_path(str(DIRECTORY / 'erdos1052-three-charged-prefix.py'))
ARM = WEIGHTED['Arm']
PRIMES = WEIGHTED['PRIMES']
NONZERO = WEIGHTED['NONZERO']
extend = WEIGHTED['extend']
endpoint_mask = WEIGHTED['endpoint_mask']
multiply_masks = WEIGHTED['multiply_masks']
members = WEIGHTED['members']
CERTIFICATES = (
    (4, (70, 18), (152, 11288)),
    (8, (51, 16), (158, 43408)),
    (16, (60, 8), (110, 1460)),
    (32, (80, 10), (149, 2867)),
    (64, (138, 14), (171, 2161)),
)


@lru_cache(maxsize=131072)
def frozen_primes(arm):
    return tuple(prime for prime, mask in zip(PRIMES, arm.residue_masks, strict=True)
                 if mask == 1 << (prime - 1))


def impossible_freezes(arms, allowed_frozen):
    freezes = tuple(map(frozen_primes, arms))
    frozen = sum(map(bool, freezes))
    permanent = sum(any(prime != 5 for prime in primes) for primes in freezes)
    spent = any(arm.multiplier == 5 for arm in arms)
    return frozen > allowed_frozen + 1 or permanent > allowed_frozen or (spent and frozen > allowed_frozen)


def advance_table(states, position):
    return {
        arm: (extend(arm, position, 1),
              extend(arm, position, 5) if arm.multiplier == 1 else None)
        for arm in {arm for arms in states for arm in arms}
    }


def weighted_extensions(arms, bits, advances, low_mask):
    spent = any(arm.multiplier == 5 for arm in arms)
    charge_choices = (None,) if spent else (None, *(index for index, bit in enumerate(bits) if bit))
    for chosen in charge_choices:
        next_arms = tuple(advances[arm][index == chosen] if bit else arm
                          for index, (arm, bit) in enumerate(zip(arms, bits, strict=True)))
        if None not in next_arms and all(arm.shift & low_mask == low_mask for arm in next_arms):
            yield tuple(sorted(next_arms))


def verify_pair_case(binary_part, precision, expected_peak):
    seed = (1 << binary_part) + 1
    initial_width = (4 * binary_part).bit_length() - 1
    root = ARM(1, 0, NONZERO, 1)
    states = {(root, root)}
    peak = 1
    for position in range(1, precision):
        advances = advance_table(states, position)
        low_mask = (1 << min(position + 1, initial_width)) - 1
        candidates = set()
        for arms in states:
            left, right = (arm.shift for arm in arms)
            parity = ((seed * left * right - 1) >> position) & 1
            for bit in (0, 1):
                candidates.update(weighted_extensions(arms, (bit, parity ^ bit), advances, low_mask))
        states = {candidate for candidate in candidates if not impossible_freezes(candidate, 0)}
        peak = max(peak, len(states))
        if not states:
            assert (position + 1, peak) == (precision, expected_peak)
            print(f'Seed {seed}: no pairs at {position + 1} bits (peak {peak:,}).', flush=True)
            return
    raise AssertionError(f'The seed-{seed} pair with budget 5 survived.')


def exponent_classes(binary_part, seed):
    quotient_residues = WEIGHTED['COUPLED']['quotient_residues']
    periods_and_residues = {
        index: quotient_residues(binary_part, seed, prime)[:2]
        for index, prime in enumerate(PRIMES) if prime != 17
    }
    common = lcm(*(period for period, _ in periods_and_residues.values()))
    assert common == 6930
    exponents = [m for m in range(1, common) if gcd(m, common) == 1]
    masks = {}
    for index, (period, residues) in periods_and_residues.items():
        by_class = {m: value for value, classes in residues.items() for m in classes}
        by_residue = {}
        for bit, m in enumerate(exponents):
            residue = by_class[m % period]
            by_residue[residue] = by_residue.get(residue, 0) | 1 << bit
        masks[index] = by_residue
    return (1 << len(exponents)) - 1, masks


def verify_case(binary_part, precision, expected_peak):
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    seed = (1 << binary_part) + 1
    initial_width = (4 * binary_part).bit_length() - 1
    all_exponents, classes = exponent_classes(binary_part, seed)

    @lru_cache(maxsize=131072)
    def endpoint_masks(arm):
        return tuple(endpoint_mask(arm, index, prime) for index, prime in enumerate(PRIMES))

    @lru_cache(maxsize=131072)
    def product_exponents(index, left, middle, right):
        prime = PRIMES[index]
        pair = multiply_masks(left, middle, prime)
        possible = multiply_masks(pair, right, prime)
        result = 0
        for residue in members(possible):
            result |= classes[index].get(residue, 0)
        return result

    def compatible(arms):
        if impossible_freezes(arms, 1):
            return False
        data = tuple(map(endpoint_masks, arms))
        if any(0 in masks for masks in data):
            return False
        allowed = all_exponents
        for index, full in enumerate(NONZERO):
            if index not in classes:
                continue
            roots = sorted(masks[index] for masks in data)
            if full in roots:
                continue
            allowed &= product_exponents(index, *roots)
            if not allowed:
                return False
        return True

    root = ARM(1, 0, NONZERO, 1)
    states = {(root, root, root)}
    peak = 1
    for position in range(1, precision):
        advances = advance_table(states, position)
        candidates = set()
        low_mask = (1 << min(position + 1, initial_width)) - 1
        for arms in states:
            left, middle, right = (arm.shift for arm in arms)
            parity = ((seed * left * middle * right + 1) >> position) & 1
            for i, j in product((0, 1), repeat=2):
                bits = (i, j, parity ^ i ^ j)
                candidates.update(weighted_extensions(arms, bits, advances, low_mask))
        states = {candidate for candidate in candidates if compatible(candidate)}
        peak = max(peak, len(states))
        if not states:
            assert (position + 1, peak) == (precision, expected_peak)
            print(f'Seed {seed}, odd step budget 5: zero survivors at {position + 1} bits '
                  f'(peak {peak:,}).', flush=True)
            return
    raise AssertionError(f'The seed-{seed} triple with budget 5 survived.')


if __name__ == '__main__':
    for binary_part, pair, triple in CERTIFICATES:
        verify_pair_case(binary_part, *pair)
        verify_case(binary_part, *triple)
