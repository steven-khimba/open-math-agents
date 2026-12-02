#!/usr/bin/env python3
"""Reject central exponents using order layers, known factors and abundance caps."""

from collections import Counter
from functools import cache
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
ORDERED = SOURCE['ORDERED']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
FIRST_EXPONENT = THIRTEEN['first_exponent']


@cache
def divisors(value):
    found = [1]
    for prime, exponent in FACTOR(value).items():
        found = [d * prime**e for d in found for e in range(exponent + 1)]
    return found


@cache
def order(base, prime):
    exponent = prime - 1
    for divisor in FACTOR(exponent):
        while exponent % divisor == 0 and pow(base, exponent // divisor, prime) == 1:
            exponent //= divisor
    return exponent


def valuation(base, exponent, prime):
    power = prime
    count = 0
    while pow(base, exponent, power) == power - 1:
        count += 1
        power *= prime
    return count


def baseline_layers(p):
    if p == 641:
        assert FACTOR(8_200_007_297) == {8_200_007_297: 1}
        assert pow(p, 64, 8_200_007_297) == 8_200_007_296
        return [(2**phase, SOURCE['known_successor'](2**phase)) for phase in range(6)] + [(64, (8_200_007_297,))]
    assert p == 205441
    fifth_pair = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-five-seventeen-source.py'))
    fifth_pair['verify_large_recipients']()
    assert FACTOR((p + 1) // 2) == {139: 1, 739: 1}
    assert FACTOR((p**2 + 1) // 2) == {17: 2, 73_020_769: 1}
    return [(1, (139, 739)), (2, (17, 73_020_769)), (4, ((p**4 + 1) // 2,)),
            (8, ((p**8 + 1) // 2,)), (16, (3_556_801,))]


def profiles(base, height, fixed, mandatory):
    known = [{} for _ in range(height + 1)]
    for prime in set(ORDERED['prime_sieve'](15)) | fixed.keys() | mandatory.keys():
        if prime == base:
            continue
        degree = order(base, prime)
        if degree % 2 == 0:
            for exponent in range(degree // 2, height + 1, degree):
                known[exponent][prime] = degree // 2
    for phase, primes in baseline_layers(base):
        for prime in primes:
            for exponent in range(phase, height + 1, 2 * phase):
                known[exponent][prime] = phase
    return known


def known_phase(pair, base, exponent, dyadic_part):
    if base == 641:
        return exponent >= 3 and dyadic_part not in ((16,) if pair == (5, 17) else (8, 16, 32))
    if pair == (5, 17):
        return dyadic_part >= 4 and dyadic_part != 32
    return exponent >= 2


def presieve(pair, fixed, floors, base, height):
    width = 19 - len(fixed)
    balance = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    external = {p: e - balance[p] for p, e in fixed.items()}
    mandatory = {p: e for p, e in balance.items() if p not in fixed and p != base}
    target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    known = profiles(base, height, fixed, mandatory)
    optional_primes = ORDERED['prime_sieve'](11)
    if pair == (5, 17):
        assert mandatory == {3: 3} and base % 8 == 1
        assert ((target.numerator >> width) * target.denominator) % 4 == 3

    survivors = []
    rejected = Counter()
    for exponent in range(2, height + 1):
        dyadic_part = exponent & -exponent
        if not known_phase(pair, base, exponent, dyadic_part):
            continue
        if pair == (13, 29) and base == 641 and dyadic_part >= 4:
            if any(p >= 109 or p**power >= 163 for p, power in FACTOR(exponent).items() if p != 2):
                rejected['large_odd_factor'] += 1
                continue
        use = {p: valuation(base, exponent, p) for p in external}
        if any(use[p] > cap for p, cap in external.items()):
            rejected['exterior'] += 1
            continue

        observed = known[exponent]
        needs = mandatory.copy()
        for prime in observed.keys() - fixed.keys():
            needs[prime] = mandatory.get(prime, 0) + valuation(base, exponent, prime)
        seen_layers = set(observed.values())
        layer_floors = [(2 * dyadic_part * d + 1)**2 for d in divisors(exponent // dyadic_part)
                        if dyadic_part * d not in seen_layers]
        if pair == (5, 17) and dyadic_part >= 4:
            # No recipient of the central row and no other seeded row can serve it.
            layer_floors.append(13**3)
        free = width - 1 - len(needs) - len(layer_floors)
        if free < 0:
            rejected['slots'] += 1
            continue

        modulus = prod(p for p in (3, 5, 13) if p in external and use[p] == external[p])
        exponents = {p: FIRST_EXPONENT(p, max(e, floors.get(p, 2)), modulus) for p, e in needs.items()}
        if None in exponents.values():
            rejected['modulus'] += 1
            continue
        mandatory_floors = [p**e for p, e in exponents.items()]
        optional = []
        if free:
            for prime in optional_primes:
                if prime in fixed or prime == base or prime in needs:
                    continue
                floor = FIRST_EXPONENT(prime, floors.get(prime, 2), modulus)
                if floor is not None:
                    optional.append(prime**floor)
            optional = sorted(optional)[:free]
            assert len(optional) == free and optional[-1] < 2048**2
        all_floors = mandatory_floors + layer_floors + optional + [base**min(exponent, 100)]
        if prod(ABUNDANCE(value) for value in all_floors) < target:
            rejected['abundance'] += 1
        else:
            survivors.append(exponent)
    return survivors, rejected


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    cases = (
        ((5, 17), {5: 1, 17: 1}, {3: 6, 7: 4, 11: 4, 13: 3},
         ((641, 15165, 13679, {'slots': 860, 'exterior': 56, 'abundance': 94}),
          (205441, 3609, 839, {'slots': 6, 'abundance': 1}))),
        ((13, 29), {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}, {5: 7, 17: 3, 19: 4},
         ((641, 4151, 2673, {'slots': 81, 'exterior': 697, 'abundance': 18, 'large_odd_factor': 226}),
          (205441, 986, 876, {'slots': 45, 'exterior': 45, 'abundance': 19}))),
    )
    for pair, fixed, floors, stages in cases:
        for base, height, count, expected in stages:
            frozen = fixed if base == 641 else fixed | {641: 2}
            survivors, rejected = presieve(pair, frozen, floors, base, height)
            assert (len(survivors), rejected) == (count, expected), (pair, base, len(survivors), rejected)
            print(f'Pair {pair}, base {base}: {sum(rejected.values()):,} rejected, {count:,} retained.', flush=True)


if __name__ == '__main__':
    verify()
