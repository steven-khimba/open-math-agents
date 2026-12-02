"""Replay the abundance gaps and seed witnesses for transfer 243."""

from collections import Counter
from fractions import Fraction
from functools import cache
from pathlib import Path
from runpy import run_path


def factors(value):
    result = Counter()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            value //= divisor
            result[divisor] += 1
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        result[value] += 1
    return result


@cache
def weights(prime):
    result = Counter({prime: 1})
    if prime != 2:
        for child, multiplicity in factors(prime + 1).items():
            for base, weight in weights(child).items():
                result[base] += multiplicity * weight
    return result


def seed_weights(exponent, primes):
    result = Counter()
    seed = 2**exponent + 1
    for prime in primes:
        assert factors(prime) == {prime: 1}
        assert seed % prime == 0
        seed //= prime
        result.update(weights(prime))
    return result, seed


def verify_seeds():
    initial = {4: (17,), 8: (257,), 16: (65537,)}
    for k, primes in initial.items():
        totals, cofactor = seed_weights(k, primes)
        assert cofactor == 1
        assert totals[3] == (4 if k == 16 else 2)
        if k == 16:
            assert set(totals) - {2, 3} == {7, 11, 83, 331, 65537}

    witnesses = {
        12: (241,),
        20: (61681,),
        24: (673,),
        25: (4051,),
        27: (3, 3, 3, 3, 87211),
        28: (17, 15790321),
        32: (641, 6700417),
        40: (257, 4278255361),
        49: (4363953127297,),
        56: (257, 5153, 54410972897),
        64: (274177,),
    }
    for exponent, primes in witnesses.items():
        totals, _ = seed_weights(exponent, primes)
        assert totals[3] > 5 or any(weight > 1 for p, weight in totals.items() if p > 3)
    print(f'Pratt witnesses exclude all odd multiples of {tuple(witnesses)}.')


def verify_odd_composites():
    witnesses = {
        23: (3, 2796203),
        29: (3, 59, 3033169),
        31: (3, 715827883),
        37: (3, 1777, 25781083),
        41: (3, 83, 8831418697),
        43: (3, 2932031007403),
        47: (3, 283, 165768537521),
        85: (3, 11, 43691),
        91: (3, 43, 2731, 224771),
        95: (3, 11, 2281),
        119: (3, 43, 43691),
        121: (3, 683, 117371),
        133: (3, 43, 4523, 174763),
        289: (3, 72251, 43691),
    }
    for exponent, primes in witnesses.items():
        totals, _ = seed_weights(exponent, primes)
        assert totals[3] > 5 or any(weight > 1 for p, weight in totals.items() if p > 3)

    primes = tuple(p for p in range(11, 48, 2) if factors(p) == {p: 1})
    composites = {q * p for q in (3, 5, 7) for p in primes}
    composites.update(p * p for p in primes if p <= 31)
    survivors = {a for a in composites if a > 80 and all(a % d for d in witnesses)}
    assert survivors == {169, 361}
    print('Pratt witnesses leave only 169 and 361 among the bounded odd composites above 80.')


def verify_gaps():
    directory = Path(__file__).parent
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    omit_at_16 = {7, 11, 83, 331, 65537}
    shifted = Fraction(3, 2) * (1 + Fraction(1, 2**16))
    one_centre, one_radius = Fraction(3, 2), Fraction(1, 2**35)
    two_centre, two_radius = Fraction(9, 8), Fraction(1, 2**24)
    cases = [
        (1, one_centre - one_radius, one_centre + one_radius, set(), 614),
        (2, two_centre - two_radius, two_centre + two_radius, set(), 268),
        (1, Fraction(768, 683), Fraction(9, 8), set(), 28),
        (2, Fraction(27, 16) / (1 + Fraction(1, 2**53)), Fraction(27, 16), set(), 23304),
        (1, shifted - Fraction(1, 2**24), shifted, omit_at_16, 18),
    ]
    square_seeds = (
        (13, 2731, {5, 19, 683, 2731}, 65),
        (19, 174763, {7, 11, 83, 331, 43691, 174763}, 18),
    )
    for prime, root, excluded, expected in square_seeds:
        totals, cofactor = seed_weights(prime, (3, root))
        assert cofactor == 1 and totals[3] == 4
        assert set(totals) - {2, 3} == excluded
        centre = Fraction(3, 2) * (1 + Fraction(1, 2**prime))
        lower = centre - Fraction(1, 2**24)
        assert lower < centre / (1 + Fraction(1, 2**(prime * prime))) < centre
        cases.append((1, lower, centre, excluded, expected))

    for budget, lower, upper, excluded, expected in cases:
        def pure_vertices(*args):
            for prime, children in pure['next_vertices'](*args):
                if prime not in excluded:
                    yield prime, children

        def could_be_prime(prime):
            return prime not in excluded and pure['could_be_prime'](prime)

        states, _ = gap(lower, upper, pure_vertices, could_be_prime,
                        base=3, budget=budget, omit_three=True)
        assert states == expected
        print(f'{budget} copies of 3, abundance in [{lower}, {upper}): {states} states.')

    assert 2 * Fraction(3, 2**44) < one_radius < two_radius
    assert shifted / (1 + Fraction(1, 2**48)) > shifted - Fraction(1, 2**24)
    assert Fraction(24, 17)**2 > Fraction(243, 128)
    assert one_centre * Fraction(1, 2**37) < one_radius


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so the certificate assertions are checked.')
    verify_seeds()
    verify_odd_composites()
    verify_gaps()
