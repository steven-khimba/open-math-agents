"""Restrict the small two-simple cases with sixteen further repeats at 641²."""

from collections import Counter
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


SEED = 641
TARGET = Fraction(2**19, SEED**2)


def abundance(value):
    return Fraction(value + 1, value)


def incoming_for(fixed, factor):
    result = Counter({SEED: 2})
    for prime, exponent in fixed.items():
        value = prime**exponent
        assert value % 4 == 1
        result.update(factor((value + 1) // 2))
    return result


def exponent_floor(prime, exponent):
    exponent = max(exponent, 2)
    return exponent + (exponent % 2 if prime % 4 == 3 else 0)


def repeated_upper(primes, unavailable=(), required=None, higher=None):
    required = {} if required is None else required
    higher = {} if higher is None else higher
    forced = prod(abundance(p**exponent_floor(p, max(e, higher.get(p, 2))))
                  for p, e in required.items() if p != SEED)
    optional = sorted(p**exponent_floor(p, higher.get(p, 2)) for p in primes
                      if p not in unavailable and p not in required)
    count = 16 - len(required.keys() - {SEED})
    assert 0 < count <= len(optional) and optional[count - 1] < 150**2
    return abundance(SEED**2) * forced * prod(map(abundance, optional[:count]))


def verify_pair_limits(primes):
    maximum = repeated_upper(primes)
    assert maximum * abundance(41)**2 < TARGET
    assert tuple(p for p in primes if p < 41 and p % 4 == 1) == (5, 13, 17, 29, 37)

    limits = {}
    for first in (5, 13, 17, 29, 37):
        if first == 5:
            # The simple 5 supplies 3. The 3² would overshoot and all
            # costs are one, so the repeated exponent must be even >= 4.
            assert abundance(5) * abundance(3**2) > TARGET
            bound = repeated_upper(primes, (first,), {3: 4})
        elif first in (13, 17):
            # Above the largest limit below, all of 3², 5², 7²
            # would be forced, and then 5² would be oversupplied.
            bound = max(repeated_upper(primes, (first,), higher={p: 3})
                        for p in (3, 5, 7))
        else:
            bound = repeated_upper(primes, (first,))
        partial = abundance(first) * bound
        limits[first] = int(partial / (TARGET - partial))
    assert limits == {5: 804, 13: 352, 17: 57, 29: 53, 37: 39}
    pairs = tuple((first, second) for first, limit in limits.items() for second in primes
                  if 17 <= first < second <= limit and second % 4 == 1)
    assert pairs == ((17, 29), (17, 37), (17, 41), (17, 53), (29, 37), (29, 41), (29, 53))
    return pairs


def verify_easy_pairs(primes, factor, pairs):
    for first, second in pairs:
        initial = {first: 1, second: 1}
        incoming = incoming_for(initial, factor)
        target = TARGET / abundance(first) / abundance(second)
        cap = repeated_upper(primes, (first, second), incoming)
        if (first, second) in ((17, 29), (17, 41), (17, 53), (29, 53)):
            assert incoming[3] >= 3 and cap < target
        else:
            forced = (3, 5, 7) if first == 29 else (3, 5)
            for prime in forced:
                assert repeated_upper(primes, (first, second), incoming, {prime: 3}) < target
            if first == 29:
                assert factor(3**2 + 1)[5] + factor(7**2 + 1)[5] + incoming[5] > 2
    print('Excluded all three simple pairs beginning at 29 and three of the four beginning at 17.')


def inventory_upper(factor, occupied, successor_inputs, width, ceiling, higher=None):
    """Relax output constraints above the ceiling instead of truncating row sizes."""
    higher = {} if higher is None else higher
    missing = {p: e - successor_inputs[p] for p, e in occupied.items()}
    assert min(missing.values()) >= 0
    positions = {p: 1 << index for index, p in enumerate(p for p, count in missing.items() if count == 1)}
    all_demands = (1 << len(positions)) - 1
    mandatory = successor_inputs.keys() - occupied.keys()
    primes = {p for p in range(3, isqrt(ceiling) + 1, 2) if factor(p) == {p: 1}} | mandatory
    states = {(0, 0): Fraction(1)}

    def assign(options, required):
        nonlocal states
        extended = {} if required else states.copy()
        for (used, previous), abundance_so_far in states.items():
            if used == width:
                continue
            for mask, weight in options.items():
                if mask & previous:
                    continue
                key = (used + 1, mask | previous)
                extended[key] = max(extended.get(key, 0), abundance_so_far * weight)
        states = extended

    for prime in sorted(primes - occupied.keys()):
        exponent = exponent_floor(prime, max(successor_inputs[prime], higher.get(prime, 2)))
        step = 2 if prime % 4 == 3 else 1
        options = {}
        while prime**exponent <= ceiling:
            value = prime**exponent
            successor = (value + 1) // 2
            if all(successor % p**(count + 1) for p, count in missing.items()):
                mask = sum(bit for p, bit in positions.items() if successor % p == 0)
                options.setdefault(mask, abundance(value))
            exponent += step
        if prime in mandatory:
            for mask in range(all_demands + 1):
                options.setdefault(mask, abundance(prime**exponent))
        assign(options, prime in mandatory)

    # Any optional row above the ceiling has at most this abundance.
    # Grant each of these rows the ability to meet any output mask.
    unrestricted = {mask: abundance(ceiling + 1) for mask in range(all_demands + 1)}
    for _ in range(width - len(mandatory)):
        assign(unrestricted, False)
    return states.get((width, all_demands), 0)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    binary = run_path(str(Path(__file__).with_name('erdos1052-small-binary-transfer.py')))
    factor = binary['factor_counts']
    primes = tuple(p for p in range(3, 150, 2) if factor(p) == {p: 1})
    verify_easy_pairs(primes, factor, verify_pair_limits(primes))

    occupied = {17: 1, 37: 1, 3: 2, 5: 2}
    incoming = incoming_for(occupied, factor)
    target = TARGET / prod(abundance(p**e) for p, e in occupied.items())
    width = 19 - len(occupied)
    assert inventory_upper(factor, occupied, incoming, width, 10_000, {11: 4}) < target
    print('The remaining pair (17, 37) forces 11 squared.')

    occupied[11] = 2
    incoming = incoming_for(occupied, factor)
    target = TARGET / prod(abundance(p**e) for p, e in occupied.items())
    width = 19 - len(occupied)
    assert factor(11**2 + 1)[61] == 1
    assert inventory_upper(factor, occupied, incoming, width, 10_000, {13: 3, 19: 4}) < target
    print('In that pair, if 13 is not squared, 19 is squared.')


if __name__ == '__main__':
    verify()
