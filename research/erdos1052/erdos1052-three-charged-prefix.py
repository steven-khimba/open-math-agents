"""Certify fixed Fermat seeds for three paths with bounded odd multipliers."""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
from runpy import run_path
from typing import NamedTuple


HERE = Path(__file__).parent
COUPLED = run_path(str(HERE / 'erdos1052-three-root-coupled.py'))
CHARGED = run_path(str(HERE / 'erdos1052-charged-two-root-prefix.py'))
PRIMES = COUPLED['PRIMES']
NONZERO = tuple((1 << prime) - 2 for prime in PRIMES)
CERTIFICATES = ((17, 136, 12420), (289, 150, 91347))
VISIBLE_GAPS = ((4, 12, 21, 13204), (5, 24, 321, 192217017),
                (6, 52, 29933, 351329300450235), (7, 52, 12846, 17648940458130702))
UNIT_DIRECT_BUDGET = 17**5
UNIT_DIRECT_PRECISION = 91
UNIT_DIRECT_PEAK = 55652
members = COUPLED['members']
multiply_masks = COUPLED['multiply_masks']
divisors = CHARGED['divisors']


class Arm(NamedTuple):
    shift: int
    last_marker: int
    residue_masks: tuple[int, ...]
    multiplier: int


@lru_cache(maxsize=524288)
def preceding(masks, gap, multiplier):
    if multiplier == 1:
        return COUPLED['preceding'](masks, gap)
    predecessors = []
    for prime, mask in zip(PRIMES, masks, strict=True):
        if multiplier % prime == 0:
            if not (mask & (1 << (prime - 1))):
                return None
            predecessors.append((1 << prime) - 2)
            continue
        inverse = pow(2, -gap, prime) * pow(multiplier, -1, prime)
        earlier = 0
        for residue in members(mask):
            earlier |= 1 << ((residue + 1) * inverse % prime)
        earlier &= ~1
        if not earlier:
            return None
        predecessors.append(earlier)
    return tuple(predecessors)


def extend(arm, position, step):
    masks = preceding(arm.residue_masks, position - arm.last_marker, step)
    if masks is None:
        return None
    multiplier = arm.multiplier * step
    return Arm(arm.shift + (multiplier << position), position, masks, multiplier)


def endpoint_mask(arm, index, prime):
    coefficient = pow(2, arm.last_marker, prime) * arm.multiplier % prime
    # Weighted earlier markers can carry above the last marker.
    prefix = arm.shift - (arm.multiplier << arm.last_marker)
    return COUPLED['root_mask'](arm.residue_masks[index], coefficient, prefix % prime, prime) & ~1


def exponent_masks(binary_part):
    seed = (1 << binary_part) + 1
    data = tuple(COUPLED['quotient_residues'](binary_part, seed, prime) for prime in PRIMES)
    common = lcm(*(period for period, _, _ in data))
    exponents = [r for r in range(1, common) if gcd(r, common) == 1]
    by_prime = []
    for period, residues, _ in data:
        quotient = {m: value for value, classes in residues.items() for m in classes}
        masks = {}
        for index, m in enumerate(exponents):
            value = quotient[m % period]
            masks[value] = masks.get(value, 0) | (1 << index)
        by_prime.append(masks)
    return (1 << len(exponents)) - 1, tuple(by_prime)


def verify_case(binary_part, budget, precision):
    seed = (1 << binary_part) + 1
    initial = (4 * binary_part if binary_part >= 4 else 2 * binary_part).bit_length() - 1
    assert all(step % (1 << initial) == 1 for step in divisors(budget))
    all_exponents, by_prime = exponent_masks(binary_part)

    @lru_cache(maxsize=262144)
    def product_exponents(index, left, middle, right):
        prime = PRIMES[index]
        pair = multiply_masks(left, middle, prime)
        possible = multiply_masks(pair, right, prime)
        result = 0
        for residue in members(possible):
            result |= by_prime[index].get(residue, 0)
        return result

    def compatible(arms):
        possible_exponents = all_exponents
        for index, prime in enumerate(PRIMES):
            if any(arm.residue_masks[index] == NONZERO[index] and arm.multiplier % prime
                   for arm in arms):
                continue  # Keeping this state is a safe relaxation.
            root_masks = [endpoint_mask(arm, index, prime) for arm in arms]
            possible_exponents &= product_exponents(index, *sorted(root_masks))
            if not possible_exponents:
                return False
        return True

    root = Arm(1, 0, NONZERO, 1)
    states = {(root,) * 3}
    peak = 1
    for position in range(1, precision):
        candidates = set()
        for arms in states:
            left, middle, right = arms
            remaining = budget // (left.multiplier * middle.multiplier * right.multiplier)
            extensions = {}
            for arm in arms:
                if arm in extensions:
                    continue
                valid = []
                for step in divisors(remaining):
                    earlier = extend(arm, position, step)
                    if earlier is not None:
                        valid.append((earlier, step))
                extensions[arm] = valid
            parity = ((seed * left.shift * middle.shift * right.shift + 1) >> position) & 1
            for i, j in product((0, 1), repeat=2):
                bits = (i, j, parity ^ i ^ j)
                if position < initial and not all(bits):
                    continue
                choices = [extensions[arm] if bit else [(arm, 1)] for arm, bit in zip(arms, bits)]
                for (a, r), (b, s), (c, t) in product(*choices):
                    if remaining % (r * s * t) == 0:
                        candidates.add(tuple(sorted((a, b, c))))
        states = {candidate for candidate in candidates if compatible(candidate)}
        peak = max(peak, len(states))
        if not states:
            return position + 1, peak
    raise AssertionError(f'Unresolved at b={binary_part}, budget={budget}: {len(states)} states.')


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    # The prime path 53, 211, 14347 has a weighted prefix 69 > 2^4.
    # Taking its residue modulo 2^4 would return wrong odd residues.
    root = Arm(1, 0, tuple(1 << (14347 % p) for p in PRIMES), 1)
    arm = extend(extend(root, 2, 17), 4, 1)
    assert arm.shift == 341
    assert all(endpoint_mask(arm, i, p) == 1 << (14347 % p) for i, p in enumerate(PRIMES))
    for budget, precision, peak in CERTIFICATES:
        assert verify_case(4, budget, precision) == (precision, peak)
        print(f'Seed 17, odd multiplier budget {budget}: '
              f'rejected at {precision} bits (peak {peak:,} states).', flush=True)
    verify_visible_gaps()
    verify_unit_direct()


def verify_visible_gaps():
    helpers = run_path(str(HERE / 'erdos1052-pure-forest-gap.py'))
    verify_gap = run_path(str(HERE / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    for exponent, bits, states, horizon in VISIBLE_GAPS:
        transfer = 17**exponent
        target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        radius = Fraction(1, 1 << bits)
        result = verify_gap(target - radius, target, helpers['next_vertices'],
                            helpers['could_be_prime'], base=17, budget=exponent - 4)
        assert result == (states, horizon)
        print(f'Transfer {transfer}: rejected the remaining {exponent - 4} returns '
              f'in a gap of width 2^-{bits} ({states:,} states).', flush=True)


def verify_unit_direct():
    CHARGED['verify_case'](3, UNIT_DIRECT_BUDGET, UNIT_DIRECT_PRECISION, UNIT_DIRECT_PEAK)
    print(f'Seed 3, odd step budget {UNIT_DIRECT_BUDGET}: '
          f'rejected at {UNIT_DIRECT_PRECISION} bits (peak {UNIT_DIRECT_PEAK:,} states).', flush=True)
    for exponent in (5, 6, 7):
        transfer = 17**exponent
        assert 5 * transfer < 8 * (1 << (transfer.bit_length() - 1))


if __name__ == '__main__':
    verify()
