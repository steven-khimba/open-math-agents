"""Reduce the simple-13 pair at input 641² by exact abundance propagation."""

from fractions import Fraction
from functools import cache
from math import gcd, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
TWO_SIMPLE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-two-simple.py'))
SEED = 641
TARGET = Fraction(2**19, SEED**2)
ABUNDANCE = TWO_SIMPLE['abundance']
TABLE_LIMIT = 370
EXPECTED = (17, 29, 37, 41, 61, 73, 89, 97, 101, 113, 137, 241)
EXHAUSTED = {
    17: (84892, 1_519_314_022_065),
    73: (76009, 78_030_149_077_219),
    89: (33, 45_950),
    97: (2669, 54_670_782_241),
    101: (1005, 399_314_020),
    113: (263, 2_549_468),
    137: (18, 3276),
    241: (18, 1393),
}


@cache
def first_exponent(prime, floor, modulus):
    step = 2 if prime % 4 == 3 else 1
    exponent = max(floor, 2)
    exponent += exponent % step
    # Modulus divides 3·5·13. For positive exponents each residue
    # cycle has period dividing 12, including a constant zero term.
    for _ in range(12):
        if gcd(pow(prime, exponent, modulus) + 1, modulus) == 1:
            return exponent
        exponent += step
    return None


def remaining_upper(width, primes, incoming, occupied, floors, modulus):
    mandatory = incoming.keys() - occupied.keys()
    free = width - len(mandatory)
    if free < 0:
        return Fraction(0)
    required = {p: first_exponent(p, max(incoming[p], floors.get(p, 2)), modulus)
                for p in mandatory}
    if None in required.values():
        return Fraction(0)
    best = prod(ABUNDANCE(p**e) for p, e in required.items())
    if free == 0:
        return best

    optional = []
    for prime in primes:
        if prime in occupied or prime in mandatory:
            continue
        exponent = first_exponent(prime, floors.get(prime, 2), modulus)
        if exponent is not None:
            optional.append(prime**exponent)
    optional = sorted(optional)[:free]
    assert len(optional) == free and optional[-1] < TABLE_LIMIT**2
    return best * prod(map(ABUNDANCE, optional))


def propagate(second, primes, factor, *, first=13, floors=None):
    occupied = {first: 1, second: 1}
    floors = {} if floors is None else floors.copy()
    while True:
        incoming = TWO_SIMPLE['incoming_for'](occupied, factor)
        if any(incoming[p] > e for p, e in occupied.items()):
            return None
        target = TARGET / prod(ABUNDANCE(p**e) for p, e in occupied.items())
        width = 19 - len(occupied)
        if target <= 1:
            assert width != 0 or target != 1 or incoming != occupied
            return None
        modulus = prod(p for p in (3, 5, 13) if p in occupied and incoming[p] == occupied[p])
        candidates = sorted((set(primes) | incoming.keys()) - occupied.keys())

        for prime in candidates:
            exponent = max(incoming[prime], floors.get(prime, 2))
            while ABUNDANCE(prime**exponent) > target:
                exponent += 1
            if exponent > 2:
                floors[prime] = exponent

        if remaining_upper(width, primes, incoming, occupied, floors, modulus) < target:
            return None
        for prime in candidates:
            exponent = first_exponent(prime, max(incoming[prime], floors.get(prime, 2)), modulus)
            if exponent is None:
                continue
            if remaining_upper(width, primes, incoming, occupied, floors | {prime: exponent + 1}, modulus) < target:
                occupied[prime] = exponent
                break
        else:
            return occupied, floors


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    binary = run_path(str(DIRECTORY / 'erdos1052-small-binary-transfer.py'))
    factor = binary['factor_counts']
    primes = tuple(p for p in range(3, TABLE_LIMIT, 2) if factor(p) == {p: 1})
    TWO_SIMPLE['verify_pair_limits'](primes)
    candidates = tuple(p for p in primes if 13 < p <= 352 and p % 4 == 1)
    assert len(candidates) == 31
    survivors = {}
    for second in candidates:
        result = propagate(second, primes, factor)
        if result is not None:
            survivors[second] = result
    assert tuple(survivors) == EXPECTED
    print(f'At simple 13, {len(candidates) - len(survivors)} of {len(candidates)} pairs excluded by abundance propagation.')
    search = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-seventeen.py'))['branch']
    for second, expected in EXHAUSTED.items():
        occupied, floors = survivors.pop(second)
        result = search(occupied, floors, factor, first_exponent)
        assert result == expected, (second, result)
        print(f'Excluded pair (13, {second}) in {result[0]:,} states (largest bound {result[1]:,}).')
    assert tuple(survivors) == (29, 37, 41, 61)
    verify_open_pair_cuts(survivors, primes, factor, search)
    print('Remaining second simple rows:', ', '.join(map(str, survivors)))
    return survivors


def verify_open_pair_cuts(survivors, primes, factor, search):
    occupied, floors = survivors[61]
    incoming = TWO_SIMPLE['incoming_for'](occupied, factor)
    assert 5 not in occupied and incoming[5] == 1
    target = TARGET / prod(ABUNDANCE(p**e) for p, e in occupied.items())
    modulus = prod(p for p in (3, 5, 13) if p in occupied and incoming[p] == occupied[p])
    assert remaining_upper(19 - len(occupied), primes, incoming, occupied,
                           floors | {5: 4}, modulus) < target
    result = search(occupied | {5: 3}, floors, factor, first_exponent)
    assert result == (15, 1134), result
    occupied = occupied | {5: 2}
    assert TWO_SIMPLE['incoming_for'](occupied, factor)[7] >= 1
    assert TWO_SIMPLE['incoming_for'](occupied | {7: 2}, factor)[5] > occupied[5]
    survivors[61] = occupied, floors | {7: 4}
    print('Pair (13, 61) requires 5 squared. The exponent-three replay took 15 states.')

    # For every odd multiple of three the odd successor of 641 cubed divides
    # the odd successor of the actual 641 power. These three ledgers overflow.
    assert factor((SEED**3 + 1) // 2) == {3: 2, 13: 1, 67: 1, 107: 1, 157: 1}
    for second, excess_prime in ((29, 3), (41, 3), (61, 13)):
        occupied, _ = survivors[second]
        incoming = TWO_SIMPLE['incoming_for'](occupied | {SEED: 3}, factor)
        assert incoming[excess_prime] > occupied[excess_prime]
    occupied, floors = survivors[37]
    result = search(occupied | {SEED: 3}, floors, factor, first_exponent)
    assert result == (80, 63_167), result
    print('Pair (13, 37) excludes 641 cubed in 80 states.')

    occupied, floors = survivors[41]
    assert 5 not in occupied and TWO_SIMPLE['incoming_for'](occupied, factor)[5] == 1
    assert TWO_SIMPLE['incoming_for'](occupied | {5: 3}, factor)[3] > occupied[3]
    for exponent, expected in ((4, (33, 2190)), (5, (40, 1664))):
        result = search(occupied | {5: exponent}, floors, factor, first_exponent)
        assert result == expected, (exponent, result)
    result = search(occupied, floors, factor, first_exponent, relaxed_row=(5, 6))
    assert result == (74, 63_004), result
    occupied = occupied | {5: 2}
    assert TWO_SIMPLE['incoming_for'](occupied | {7: 2}, factor)[5] > occupied[5]
    survivors[41] = occupied, floors | {7: 4}
    print('Pairs (13, 41) and (13, 61) require 5 squared and a multiple of four on 7.')

    five_power_replays = {
        29: {5: (5001, 41_291_680_620), 6: (122, 42_667)},
        37: {4: (483, 87_809_904), 5: (191, 41_131_450), 6: (97, 1_312_619),
             7: (775, 8_069_447_099), 8: (545, 3_277_708_597),
             10: (120, 2_789_602), 11: (212, 262_660_902), 12: (178, 149_461_044),
             13: (164, 141_533_501)},
    }
    for second, cases in five_power_replays.items():
        occupied, floors = survivors[second]
        for exponent, expected in cases.items():
            result = search(occupied | {5: exponent}, floors, factor, first_exponent)
            assert result == expected, (second, exponent, result)
        print(f'Pair (13, {second}) excludes these exponents of 5: {tuple(cases)}.')

    occupied, floors = survivors[37]
    assert 5 not in occupied and TWO_SIMPLE['incoming_for'](occupied, factor)[5] == 3
    assert TWO_SIMPLE['incoming_for'](occupied | {5: 9}, factor)[3] > occupied[3]
    result = search(occupied, floors, factor, first_exponent, relaxed_row=(5, 14))
    assert result == (3727, 29_006_418_872), result
    occupied = occupied | {5: 3}
    incoming = TWO_SIMPLE['incoming_for'](occupied, factor)
    target = TARGET / prod(ABUNDANCE(p**e) for p, e in occupied.items())
    modulus = prod(p for p in (3, 5, 13) if p in occupied and incoming[p] == occupied[p])
    assert 11 not in occupied and first_exponent(11, max(floors.get(11, 2), incoming[11]), modulus) == 2
    assert remaining_upper(19 - len(occupied), primes, incoming, occupied,
                           floors | {11: 3}, modulus) < target
    occupied = occupied | {11: 2}
    target /= ABUNDANCE(11**2)
    incoming = TWO_SIMPLE['incoming_for'](occupied, factor)
    assert incoming[3] == occupied[3] and SEED % 3 == 2
    assert incoming[19] >= 1 and ABUNDANCE(19**2) > target
    assert incoming[61] >= 1 and ABUNDANCE(17**2) > target and 17 % 3 == 2
    assert incoming[7] == occupied[7] and (61**3 + 1) % 7 == 0
    for prime, exponent, expected in (
        (17, 4, (929, 39_703_831)),
        (31, 2, (8661, 221_292_310_756_537)),
        (61, 2, (711, 192_260_609)),
    ):
        result = search(occupied | {prime: exponent}, floors, factor, first_exponent)
        assert result == expected, (prime, exponent, result)
    survivors[37] = occupied, floors | {17: 6, 19: 4, 31: 4, 61: 4}
    print('Pair (13, 37) requires 5 cubed, 11 squared, an even exponent on 641, and exponent at least four on 19.')
    print('Pair (13, 37) requires exponent at least four on 61 and excludes 17 to the fourth and 31 squared.')


if __name__ == '__main__':
    verify()
