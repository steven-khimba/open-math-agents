"""Replay normalized abundance restrictions on pure negative binary layers."""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path


HORIZON = 12
VERTEX_MODULI = (3, 5, 7, 11, 13, 19, 29, 37, 113, 421)
EXPONENT_MODULI = (3, 5, 7)
MODULUS = 1260


def viable_profiles(binary_index, horizon=HORIZON, *, vertex_moduli=VERTEX_MODULI):
    """Return possible visible sums, path counts, and presence of the second terminal."""
    unit = 1 << horizon
    powers = tuple(pow(2, binary_index, p) for p in vertex_moduli)

    @cache
    def vertex_allowed(exponent, offset):
        return all(
            (power * pow(2, exponent, p) - offset) % p not in (0, p - 1)
            for p, power in zip(vertex_moduli, powers)
        )

    def terminal_allowed(exponent):
        return (
            all((binary_index + exponent) % p for p in EXPONENT_MODULI)
            and vertex_allowed(exponent, 1)
        )

    @cache
    def further_weights(exponent, offset):
        weights = {0}
        for cost in range(1, horizon - exponent + 1, 2):
            next_exponent = exponent + cost
            next_offset = (offset << cost) + 1
            if vertex_allowed(next_exponent, next_offset):
                contribution = 1 << (horizon - next_exponent)
                weights.update(contribution + w for w in further_weights(next_exponent, next_offset))
        return weights

    # The negative-layer estimate already forces 2x-1 and its parent 4x-3.
    if not terminal_allowed(1) or not vertex_allowed(2, 3):
        return set()
    compulsory = (unit // 2) + (unit // 4)
    profiles = {(compulsory + extra, 1, False) for extra in further_weights(2, 3)}
    for exponent in range(3, horizon + 1, 2):
        if not terminal_allowed(exponent):
            continue
        initial = 1 << (horizon - exponent)
        weights = {initial + extra for extra in further_weights(exponent, 1)}
        previous = profiles.copy()
        profiles.update(
            (total + weight, count + 1, second or exponent == 3)
            for total, count, second in previous
            for weight in weights
            if total + weight < unit
        )
    return {
        (total, count, second)
        for total, count, second in profiles
        if total < unit <= total + count + 2
    }


def verify():
    assert all(pow(2, MODULUS, p) == 1 for p in VERTEX_MODULI)
    surviving = [b for b in range(0, MODULUS, 4) if viable_profiles(b)]
    assert surviving == [0]
    print(f'For B divisible by 4 and B >= 13, surviving residues modulo {MODULUS}: {surviving}')

    # B=4 is below the normalized cutoff, B=8 fails the Mersenne
    # exponent test, and B=12 can use a one-bit shorter cutoff.
    pure_gap = run_path(str(Path(__file__).with_name('erdos1052-pure-prime-layer-gap.py')))
    lower, upper = Fraction(1060, 1000), Fraction(1142, 1000)
    assert lower < Fraction(17, 16) * (1 - Fraction(2, 16**3)) < Fraction(17, 16) < upper
    pure_gap['verify_gap'](lower, upper, omit_three=True)
    assert (8 + 1) % 3 == 0
    assert not viable_profiles(12, horizon=11)

    # If B = 4b or 8b and 315 divides odd b, one larger residue remains.
    four_moduli = (*VERTEX_MODULI, 17)
    eight_moduli = (7, 19, 31, 127, 181, 257)
    assert all(pow(2, 2520, p) == 1 for p in four_moduli)
    assert all(pow(2, 5040, p) == 1 for p in eight_moduli)
    assert not viable_profiles(1260, vertex_moduli=four_moduli)
    assert not viable_profiles(2520, horizon=20, vertex_moduli=eight_moduli)
    print('No pure negative layer at k=4 or k=8.')

    prime_residues = {r for r in range(MODULUS) if gcd(r, MODULUS) == 1} | {7}
    twice_prime = {2 * ell % MODULUS for ell in prime_residues}
    refinement_moduli = tuple(
        p for p in range(3, 8000, 2)
        if pow(2, MODULUS, p) == 1 and all(p % d for d in range(3, isqrt(p) + 1, 2))
    )
    small_dyadic = []
    for binary_index in sorted(twice_prime):
        profiles = viable_profiles(binary_index, vertex_moduli=refinement_moduli)
        if profiles:
            assert all(second for _, _, second in profiles), (binary_index, profiles)
            small_dyadic.append(binary_index)
    assert small_dyadic == [MODULUS - 2]
    print(f'For k=2 and ell >= 7, terminal 8x-1 is forced in the {len(small_dyadic)} surviving classes.')
    print(f'Surviving B residues modulo {MODULUS}: {small_dyadic}')


if __name__ == '__main__':
    verify()
