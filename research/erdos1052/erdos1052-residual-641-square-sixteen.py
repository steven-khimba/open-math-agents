"""Exclude sixteen additional repeats and a single simple 11 at input 641²."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


SEED = 641
TARGET = Fraction(2**19, SEED**2)
FIXED = {3: 2, 5: 2, 11: 1, 13: 2, 19: 2, 29: 2, 31: 2}


def abundance(value):
    return Fraction(value + 1, value)


def verify_forced_squares(primes, factor):
    # 3² and 13² already supply both copies of 5. The 17 is repeated
    # and cannot have exponent two (supplies 5) or three (supplies 3³).
    assert factor(3**2 + 1)[5] + factor(13**2 + 1)[5] == 2
    assert factor(13**2 + 1)[17] == 1 and factor(19**2 + 1)[181] == 1
    assert factor(17**2 + 1)[5] == 1 and factor(17**3 + 1)[3] == 3
    required = {3: 2, 5: 2, 13: 2, 17: 4, 19: 2, 181: 2}
    restricted = {p: 4 if p % 4 == 3 else 3 for p in primes
                  if p not in (3, 13) and (p**2 + 1) % 5 == 0}

    for tested in (29, 31):
        floors = restricted | {tested: 4}
        optional = sorted(p ** floors.get(p, 2) for p in primes if p != 11 and p not in required)
        optional = optional[:16 - len(required)]
        assert len(optional) == 16 - len(required) and optional[-1] < 150**2
        upper = abundance(SEED**2) * prod(abundance(p**e) for p, e in required.items())
        upper *= prod(map(abundance, optional))
        assert upper < TARGET / abundance(11)


@cache
def first_exponent(prime, starting_at, modulus):
    exponent = max(starting_at, 4 if prime == 17 else 2)
    step = 2 if prime % 4 == 3 else 1
    exponent += exponent % step
    # The modulus divides 3·5·13. Once e >= 1, all powers of any
    # integer modulo it are periodic in e with period dividing 12.
    for _ in range(12):
        if gcd(pow(prime, exponent, modulus) + 1, modulus) == 1:
            return exponent
        exponent += step
    return None


def next_limit(target, width, last, floors):
    numerator, denominator = target.as_integer_ratio()
    floors = sorted(floors)
    suffix_numerators = [denominator]
    suffix_denominators = [numerator]
    for floor in reversed(floors):
        suffix_numerators.append(suffix_numerators[-1] * (floor + 1))
        suffix_denominators.append(suffix_denominators[-1] * floor)

    def permits(value):
        larger_floors = len(floors) - bisect_right(floors, value)
        free = width - larger_floors
        return ((value + 1)**free * suffix_numerators[larger_floors]
                >= value**free * suffix_denominators[larger_floors])

    low, high = last + 1, width * numerator // (numerator - denominator) + 1
    if low >= high or not permits(low):
        return last
    while high - low > 1:
        middle = (low + high) // 2
        if permits(middle):
            low = middle
        else:
            high = middle
    return low


def verify_search(factor, twos):
    supplied = Counter({SEED: 2})
    for prime, exponent in FIXED.items():
        successor = prime**exponent + 1
        supplied.update(factor(successor >> twos(successor)))
    target = TARGET / prod(abundance(p**e) for p, e in FIXED.items())
    assert supplied == {SEED: 2, 3: 1, 5: 2, 13: 2, 17: 1, 37: 1, 181: 1, 421: 1}
    visits = 0
    caps = Counter()

    @cache
    def primes_through(limit):
        return tuple(p for p in range(3, limit + 1, 2) if factor(p) == {p: 1})

    def visit(remaining, width, last, occupied, incoming, chosen):
        nonlocal visits
        visits += 1
        if remaining == 1:
            assert width != 0 or incoming != occupied, chosen
            return
        if remaining < 1 or width <= 0:
            return
        mandatory = {p: e for p, e in incoming.items() if p not in occupied}
        if len(mandatory) > width:
            return
        saturated = tuple(p for p, e in occupied.items() if incoming[p] == e)
        modulus = prod(p for p in saturated if p in (3, 5, 13))
        starts = {p: first_exponent(p, e, modulus) for p, e in mandatory.items()}
        if None in starts.values():
            return
        high = next_limit(remaining, width, last, tuple(p**e for p, e in starts.items()))
        caps[width] = max(caps[width], high)
        if high <= last:
            return
        candidates = starts if len(starts) == width else {
            p: first_exponent(p, mandatory.get(p, 2), modulus)
            for p in primes_through(isqrt(high)) if p not in occupied
        }

        for prime, exponent in candidates.items():
            if exponent is None:
                continue
            step = 2 if prime % 4 == 3 else 1
            while prime**exponent <= high:
                value = prime**exponent
                if value > last:
                    visit_value(value, prime, exponent, saturated, remaining,
                                width, occupied, incoming, chosen)
                exponent += step

    def visit_value(value, prime, exponent, saturated, remaining, width, occupied, incoming, chosen):
        assert value % 4 == 1
        successor = (value + 1) // 2
        if any(successor % p == 0 for p in saturated):
            return
        target = remaining / abundance(value)
        if target < 1 or ((target == 1) != (width == 1)):
            return
        supplied = Counter(incoming) + Counter(factor(successor))
        used = occupied | {prime: exponent}
        if any(supplied[p] > e for p, e in used.items()) or len(supplied.keys() - used.keys()) > width - 1:
            return
        visit(target, width - 1, value, used, supplied, (*chosen, value))

    visit(target, 11, 1, FIXED, supplied, ())
    return visits, dict(caps)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    binary = run_path(str(Path(__file__).with_name('erdos1052-small-binary-transfer.py')))
    factor = binary['factor_counts']
    primes = tuple(p for p in range(3, 150, 2) if factor(p) == {p: 1})
    verify_forced_squares(primes, factor)
    visits, caps = verify_search(factor, binary['twos'])
    assert visits == 34 and max(caps.values()) == 251_897
    print(f'Excluded the sixteen-repeat case with one simple row in {visits} states.')
    print(f'Largest next-value bound: {max(caps.values()):,}.')


if __name__ == '__main__':
    verify()
