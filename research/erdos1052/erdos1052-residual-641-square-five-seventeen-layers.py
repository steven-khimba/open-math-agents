#!/usr/bin/env python3
"""Verify extra exponent exclusions for the singleton-source (5, 17) component."""

from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
PRESIEVE = run_path(str(DIRECTORY / 'erdos1052-fermat-exponent-presieve.py'))
FACTOR = PRESIEVE['FACTOR']
Q = 205_441
FIXED = {5: 1, 17: 1, 641: 2}
FLOORS = {3: 6, 7: 4, 11: 4, 13: 3}
HEIGHT = 3609
LARGE_PRIME = 8_882_554_088_935_072_214_934_259_329_121
LAYERS = {
    12: (61_057, 5_850_913, LARGE_PRIME),
    20: (476_921,),
    24: (3_476_881,),
    36: (11_147_329,),
    60: (13_949_161,),
    72: (369_793,),
    76: (61_561, 3_803_497),
    84: (3_841_993,),
    92: (103_409,),
    104: (184_081,),
    108: (170_641,),
    120: (578_881,),
    140: (779_521,),
    168: (68_209,),
    180: (10_270_441,),
    196: (60_761,),
    204: (2_913_529, 15_428_521),
    228: (22_666_849,),
    300: (133_801, 11_701_801),
    312: (164_113,),
    360: (154_081,),
    364: (76_441,),
    380: (4_683_121,),
    396: (489_457,),
    468: (63_649,),
    504: (132_049,),
    540: (122_041,),
    684: (132_697,),
    780: (1_926_601,),
    836: (4_064_633, 5_943_961),
    972: (365_473, 5_894_209, 12_167_497),
    1_012: (131_561,),
    1_036: (217_561,),
    1_188: (285_121,),
    1_512: (250_993, 619_921),
    1_540: (458_921,),
    1_932: (189_337,),
    2_700: (2_462_401,),
    2_916: (64_153, 1_160_569, 5_849_497, 8_695_513),
    3_108: (410_257,),
    3_420: (1_655_281,),
    3_564: (613_009,),
}


def verify_layers():
    first = 15_944_252_395_396_909
    second = 730_540_484_726_806_434_057_599
    proven = {8_609, 7_515_073}
    assert all(FACTOR(prime) == {prime: 1} for prime in proven)
    for prime, factors in ((first, (8_609, 7_515_073)),
                           (second, (first,)), (LARGE_PRIME, (second,))):
        divisor = prod(factors)
        assert set(factors) <= proven and divisor > isqrt(prime) and (prime - 1) % divisor == 0
        assert pow(2, prime - 1, prime) == 1
        assert all(gcd(pow(2, (prime - 1) // p, prime) - 1, prime) == 1 for p in factors)
        proven.add(prime)
    for half_order, primes in LAYERS.items():
        order = 2 * half_order
        for prime in primes:
            assert prime in proven or FACTOR(prime) == {prime: 1}
            assert prime not in FIXED.keys() | {3, Q} and prime % 8 == 1
            assert pow(Q, order, prime) == 1
            assert all(pow(Q, order // p, prime) != 1 for p in FACTOR(order))


def extra_exclusions():
    survivors, _ = PRESIEVE['presieve']((5, 17), FIXED, FLOORS, Q, HEIGHT)
    baseline = PRESIEVE['profiles'](Q, HEIGHT, FIXED, {3: 3})
    optional_primes = PRESIEVE['ORDERED']['prime_sieve'](11)
    abundance = PRESIEVE['ABUNDANCE']
    first_exponent = PRESIEVE['FIRST_EXPONENT']
    valuation = PRESIEVE['valuation']
    original_target = PRESIEVE['ORDERED']['TARGET']
    target = original_target / prod(abundance(p**e) for p, e in FIXED.items())
    excluded = {}
    for exponent in survivors:
        known = baseline[exponent] | {
            p: half_order
            for half_order, primes in LAYERS.items()
            if exponent % (2 * half_order) == half_order
            for p in primes
        }
        if known == baseline[exponent]:
            continue
        assert not known.keys() & FIXED.keys()
        needs = {3: 3} | {p: valuation(Q, exponent, p) for p in known}
        dyadic = exponent & -exponent
        layer_floors = [(2 * dyadic * d + 1)**2 for d in PRESIEVE['divisors'](exponent // dyadic)
                        if dyadic * d not in known.values()]
        # The 5-mod-8 parity row is separate from all known and unseen layers.
        layer_floors.append(13**3)
        free = 16 - 1 - len(needs) - len(layer_floors)
        if free < 0:
            excluded[exponent] = 'slots'
            continue
        mandatory_rows = [p**first_exponent(p, max(e, FLOORS.get(p, 2)), 1) for p, e in needs.items()]
        optional_rows = sorted(p**first_exponent(p, FLOORS.get(p, 2), 1) for p in optional_primes
                               if p not in FIXED.keys() | needs.keys() | {Q})[:free]
        if free:
            assert len(optional_rows) == free and optional_rows[-1] < 2048**2
        all_floors = mandatory_rows + layer_floors + optional_rows + [Q**min(exponent, 100)]
        if prod(abundance(value) for value in all_floors) < target:
            excluded[exponent] = 'abundance'
    return len(survivors), excluded


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    verify_layers()
    count, excluded = extra_exclusions()
    assert count == 839
    expected_slots = (1428, 1596, 1764, 1980, 2052, 2268, 2340,
                      2508, 2700, 2916, 3060, 3300, 3420, 3564)
    expected_abundance = (420, 756, 900, 924, 1092, 1188, 1512, 1540, 1560,
                          1620, 1932, 2436, 3036, 3108, 3240)
    assert tuple(e for e, reason in excluded.items() if reason == 'slots') == expected_slots
    assert tuple(e for e, reason in excluded.items() if reason == 'abundance') == expected_abundance
    print(f'{len(excluded)} additional exponents excluded. {count - len(excluded)} retained.', flush=True)


if __name__ == '__main__':
    verify()
