"""Replay normalized abundance restrictions on pure negative binary layers."""

from fractions import Fraction
from functools import cache
from math import isqrt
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


def is_prime(n):
    return n == 2 or (n > 2 and n % 2 == 1
                      and all(n % q for q in range(3, isqrt(n) + 1, 2)))


def verify_small_squared_indices():
    horizon = 20
    moduli = tuple(p for p in range(3, 50_000, 2) if is_prime(p))
    # For ell=3 and 5 the top seed factor has a prime below x.
    for ell, divisor in ((3, 37), (5, 5)):
        x = 1 << (2 * ell)
        assert is_prime(divisor) and divisor < x and ((x**ell + 1) // (x + 1)) % divisor == 0

    limit = 1_000_000
    candidates = 0
    for ell in range(629, limit, 630):
        binary_index = 2 * ell
        if not all(is_prime(n) for n in (ell, binary_index + 1, binary_index + 3)):
            continue
        candidates += 1
        assert binary_index >= horizon + 1
        assert moduli[-1].bit_length() <= binary_index
        assert not viable_profiles(binary_index, horizon, vertex_moduli=moduli), ell
    assert candidates == 54
    print(f'No pure prime-square top layer at k=2 and ell<{limit:,}: {candidates} prime triples.')


def verify_third_terminal_bounds(verify_gap):
    """Replay the residue and abundance inequalities at k=2."""
    first_moduli = tuple(
        p for p in range(3, 8000, 2) if is_prime(p) and pow(2, MODULUS, p) == 1
    )
    assert first_moduli[-1].bit_length() <= 13
    first_phase = []
    for index in range(2, MODULUS, 4):
        profiles = viable_profiles(index, vertex_moduli=first_moduli)
        if profiles:
            assert all(second for _, _, second in profiles), index
            first_phase.append(index)
    assert first_phase == [430, 1150, 1258]

    period = 2 * MODULUS
    moduli = tuple(p for p in range(3, 50_000, 2) if is_prime(p) and pow(2, period, p) == 1)
    assert min(first_phase) >= max(21, moduli[-1].bit_length())
    second_phase = [
        index for base in first_phase for index in (base, base + MODULUS)
        if viable_profiles(index, 20, vertex_moduli=moduli)
    ]
    assert second_phase == [period - 2]

    # B=6 and B=10 lie below the first finite-scale cutoff.
    lower, upper = Fraction(1009, 1000), Fraction(1032, 1000)
    assert lower < Fraction(65, 64) * (1 - Fraction(2, 64**3)) < Fraction(65, 64) < upper
    verify_gap(lower, upper, omit_three=True)
    assert (1 << 11) - 1 == 23 * 89
    # At B=2 with no index factor 3, the correction begins at index 5.
    correction = Fraction(16, 15 * 4**5)
    lower, upper = Fraction(1245, 1000), Fraction(1252, 1000)
    assert lower < Fraction(5, 4) * (1 - correction) < Fraction(5, 4) < upper
    verify_gap(lower, upper, omit_three=True)
    # If 3 divides the squarefree index and the index exceeds 3, the correction
    # after the 3 term is positive and bounded by the same tail.
    center = Fraction(16, 13)
    verify_gap(center * (1 - correction), center, omit_three=True)

    # The leading log bound excludes a cost-7 continuation of 4x-3.
    x = 8192
    attempted = (1 - Fraction(1, 256) + Fraction(1, 512) + Fraction(1, 2048)
                 + Fraction(1, 2**18) + Fraction(1, 3072))
    assert Fraction(x, x - 1) * attempted < 1 - Fraction(1, x)
    # Once that continuation is excluded, the other path must double nine times.
    leading = 1 - Fraction(1, 2**11) + Fraction(1, 2**16) + Fraction(1, 2**21) + Fraction(1, 3072)
    assert Fraction(2**15, 2**15 - 1) * leading < 1 - Fraction(1, 2**15)

    def lower(y):
        return Fraction(y, 8) - Fraction(13, 16) - Fraction(2, x)

    def upper(y, z):
        return Fraction(101, 100) * (z / 3 + Fraction(y, 4096) + Fraction(y, 512))

    assert Fraction(5 * x, 16 * (x - 1)) <= Fraction(1, 3)
    assert 1 + Fraction(1, x) < Fraction(101, 100)
    assert Fraction(4, 8) - Fraction(13, 16) + Fraction(1 + Fraction(6, x), 32) < 0
    assert Fraction(8, 8) - Fraction(13, 16) + Fraction(14, 32 * x) < Fraction(1, 4)
    assert Fraction(16, 8) - Fraction(13, 16) + Fraction(22, 32 * x) < Fraction(5, 4)
    assert Fraction(1 + Fraction(6, x), 32) < Fraction(13, 16)
    assert lower(8) > upper(8, Fraction(1, 2))
    assert lower(16) > upper(16, Fraction(2))
    assert lower(32) > upper(32, Fraction(8))
    assert Fraction(1, 8) > Fraction(101, 100) * (
        Fraction(1, 12) + Fraction(1, 4096) + Fraction(1, 512))
    assert Fraction(x, 768 * (x - 1)) < Fraction(1, 512)
    assert (2 * (period - 2) + 7) % 3 == 0
    print(f'At k=2, B = {period - 2} mod {period}; a third terminal is required by 2B+5.')


def verify_odd_binary_exponents(verify_gap):
    # For B odd and >=3, x>=8. All terminals have even positive offsets.
    assert 1 - Fraction(1, 16) - Fraction(1, 32) > Fraction(16, 21)
    # At B=1 the initial layer owns 3. Either missing factor in the
    # squarefree index places abundance in the pure no-3 gap.
    lower = Fraction(1319, 1000)
    assert Fraction(3, 2) * (1 - Fraction(1, 24)) > lower
    assert Fraction(4, 3) * (1 - Fraction(1, 96)) > lower
    verify_gap(lower, Fraction(2), omit_three=True)
    print('At k=1, any pure negative layer has a squarefree index divisible by 15.')


def verify_larger_dyadic_part(k, horizon, small_primes):
    """Exclude the single residue left after the modulus-1260 screen."""
    binary_index = 315 * k
    period = 2 * binary_index
    unit = 1 << horizon
    fermat_number = (1 << k) + 1
    moduli = tuple(p for p in small_primes if pow(2, period, p) == 1) + (fermat_number,)
    assert k >= 16 and k & (k - 1) == 0
    assert horizon % 2 == 0 and binary_index >= horizon + 3
    assert all(1 < p < 1 << binary_index and p % 2 for p in moduli)
    assert all(pow(2, period, p) == 1 for p in moduli)
    residues = [tuple(pow(2, binary_index, p) for p in moduli)]
    for _ in range(horizon):
        residues.append(tuple(2 * r % p for r, p in zip(residues[-1], moduli)))

    @cache
    def allowed(exponent, offset):
        return all((r - offset) % p not in (0, p - 1)
                   for r, p in zip(residues[exponent], moduli))

    def advance(exponent, endpoint):
        last, offset = endpoint
        cost = exponent - last
        if cost % 2:
            offset = (offset << cost) + 1
            if allowed(exponent, offset):
                return exponent, offset
        return None

    known_upper = {}

    def path_upper(first, endpoint):
        """Upper bound an individual path's remaining weight, including its tail."""
        trail = []
        key = first, endpoint
        while key not in known_upper:
            exponent, last_vertex = key
            first_odd_step = exponent + (last_vertex[0] - exponent + 1) % 2
            for candidate in range(first_odd_step, horizon + 1, 2):
                successor = advance(candidate, last_vertex)
                if successor is not None:
                    # Later first steps are at least two exponents higher.
                    trail.append((key, unit >> candidate))
                    key = candidate + 1, successor
                    break
            else:
                known_upper[key] = 1
                break
        total = known_upper[key]
        for key, weight in reversed(trail):
            total += weight
            known_upper[key] = total
        return total

    terminals = {
        e for e in range(3, horizon + 1, 2)
        if all((binary_index + e) % p for p in EXPONENT_MODULI) and allowed(e, 1)
    }
    unborn_upper = [0] * (horizon + 2)
    for e in range(horizon, 2, -1):
        unborn_upper[e] = unborn_upper[e + 1]
        if e in terminals:
            unborn_upper[e] += (unit >> e) + path_upper(e + 1, (e, 1))

    pending = [(3, 3 * (unit // 4), ((2, 3),))]
    visited = 0
    while pending:
        e, weight, endpoints = pending.pop()
        visited += 1
        future = sum(path_upper(e, endpoint) for endpoint in endpoints) + unborn_upper[e]
        # The unseen terminal tail is at most 4/3 units before normalization.
        if weight + future + 1 < unit:
            continue
        assert e <= horizon, (k, horizon, weight, endpoints)
        increment = unit >> e
        choices = [(weight, ())]
        for endpoint in endpoints:
            successor = advance(e, endpoint)
            stay = [(total, updated + (endpoint,)) for total, updated in choices]
            if successor is not None:
                stay.extend((total + increment, updated + (successor,))
                            for total, updated in choices if total + increment < unit)
            choices = stay
        for total, updated in choices:
            pending.append((e + 1, total, updated))
            if e in terminals and total + increment < unit:
                pending.append((e + 1, total + increment, updated + ((e, 1),)))
    return visited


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

    small_primes = tuple(p for p in range(3, 2000, 2) if is_prime(p))
    larger_horizons = {16: 40, 32: 76, 64: 144, 128: 272, 256: 528, 512: 1040, 1024: 2064}
    for k, horizon in larger_horizons.items():
        states = verify_larger_dyadic_part(k, horizon, small_primes)
        print(f'No pure negative layer at k={k}: cutoff {horizon}, {states:,} states.')

    verify_odd_binary_exponents(pure_gap['verify_gap'])
    verify_third_terminal_bounds(pure_gap['verify_gap'])
    verify_small_squared_indices()


if __name__ == '__main__':
    verify()
