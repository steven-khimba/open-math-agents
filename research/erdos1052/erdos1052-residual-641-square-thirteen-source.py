"""Locate the unique source after freezing six rows for the pair (13, 37)."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
ORDERED = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-seventeen.py'))
FACTOR = cache(run_path(str(DIRECTORY / 'erdos1052-small-binary-transfer.py'))['factor_counts'])
ABUNDANCE = ORDERED['ABUNDANCE']
NEXT_LIMIT = ORDERED['ONE_SIMPLE']['next_limit']
SEED = 641
FIXED = {13: 1, 37: 1, 3: 2, 7: 2, 5: 3, 11: 2}
FIRST_RETURN = 237_169


def output_windows(input_product, width, target, fixed_caps):
    dyadic = 2**width
    for output in range(input_product // dyadic + 1, (target * input_product) // dyadic + 1):
        if output % 2 and all(output % prime**(cap + 1) for prime, cap in fixed_caps.items()):
            yield output


@cache
def first_exponent(prime, exponent):
    # All positive powers modulo 3, 5 and 7 have period dividing 12.
    step = 2 if prime % 4 == 3 or prime % 3 == 2 else 1
    exponent += exponent % step
    for _ in range(12):
        if gcd(pow(prime, exponent, 105) + 1, 105) == 1:
            return exponent
        exponent += step
    return None


def exclude_multivertex_source(width, output, fixed, seed, input_exponent, seed_floor, first_return):
    """Replay a putative multi-row source with only the given external seed."""
    target = Fraction(2**width * output, seed**input_exponent)
    outgoing = FACTOR(output)
    outside = fixed.keys() | {19, 61}
    visits = largest_limit = 0

    def visit(remaining, rows, last, occupied, incoming, exterior, numerator, denominator):
        nonlocal visits, largest_limit
        visits += 1
        if remaining == 1:
            assert rows != 0 or incoming != occupied or exterior != outgoing
            return
        if remaining < 1 or rows < 1:
            return
        mandatory = {p: max(e, seed_floor if p == seed else 2) for p, e in incoming.items() if p not in occupied}
        optional = rows - len(mandatory)
        if optional < 0:
            return
        starts = {p: first_exponent(p, e) for p, e in mandatory.items()}
        if None in starts.values():
            return
        limit = NEXT_LIMIT(remaining, rows, last, tuple(p**e for p, e in starts.items()))
        if incoming[seed] < occupied.get(seed, seed_floor):
            # Some future row must return at least one factor of the seed.
            limit = min(limit, NEXT_LIMIT(remaining, rows, last, (first_return,)))
        if limit <= last:
            return
        largest_limit = max(largest_limit, limit)
        saturated = {p for p, e in occupied.items() if incoming[p] == e}
        forbidden = outside | outgoing.keys() | occupied.keys()
        recipients = (mandatory.keys() | occupied.keys() | outgoing.keys()) - saturated

        def try_value(value, prime, exponent):
            if not last < value <= limit or value % 4 != 1 or prime in forbidden:
                return
            if exponent < max(seed_floor if prime == seed else 2, incoming[prime]):
                return
            left = remaining / ABUNDANCE(value)
            if left < 1 or ((left == 1) != (rows == 1)):
                return
            successor = (value + 1) // 2
            if gcd(successor, 105) > 1 or any(successor % p == 0 for p in saturated):
                return
            factors = ORDERED['bounded_successor_factors'](successor, recipients, optional - (prime not in mandatory))
            if factors is None or factors.keys() & (outside - outgoing.keys()):
                return
            inner = incoming + Counter({p: e for p, e in factors.items() if p not in outgoing})
            outer = exterior + Counter({p: e for p, e in factors.items() if p in outgoing})
            if any(outer[p] > outgoing[p] for p in outer):
                return
            used = occupied | {prime: exponent}
            if any(inner[p] > e for p, e in used.items()) or len(inner.keys() - used.keys()) > rows - 1:
                return
            visit(left, rows - 1, value, used, inner, outer,
                  {p for p in numerator | {prime} if left.numerator % p == 0},
                  {p for p in denominator | factors.keys() if left.denominator % p == 0})

        if rows <= 2:
            for value in ORDERED['tail_candidates'](remaining, rows, last, mandatory, numerator | denominator):
                powers = FACTOR(value)
                if len(powers) == 1:
                    ((prime, exponent),) = powers.items()
                    try_value(value, prime, exponent)
            return

        if optional == 0:
            primes = starts.items()
        else:
            root = isqrt(limit)
            primes = ((p, first_exponent(p, mandatory.get(p, 2)))
                      for p in ORDERED['prime_sieve'](root.bit_length()) if p <= root and p not in forbidden)
        for prime, exponent in primes:
            if exponent is None:
                continue
            step = 2 if prime % 4 == 3 or prime % 3 == 2 else 1
            value = prime**exponent
            while value <= limit:
                try_value(value, prime, exponent)
                exponent += step
                value *= prime**step

    visit(target, width, 1, {}, Counter({seed: input_exponent}), Counter(),
          set(FACTOR(target.numerator)), set(FACTOR(target.denominator)))
    return visits, largest_limit


def verify_small_sources(seed, input_exponent, minimum_exponent, caps):
    seed_product = seed**input_exponent
    seed_cap = ABUNDANCE(seed**minimum_exponent)
    for prime in (19, 61):
        # In a two-row component the other seed must return to this one.
        assert all(pow(prime, e, seed) != seed - 1 for e in range(1, 64))
        cap = seed_cap * ABUNDANCE(prime**64)
        assert not tuple(output_windows(seed_product * prime, 2, cap, caps))

    for donor, other in ((19, 61), (61, 19)):
        # In a three-row component containing both seeds, at least one
        # returns to this seed. The other already has exponent at least 4.
        cap = seed_cap * ABUNDANCE(donor**64)
        input_product = seed_product * donor * other
        next_exponent = 6 if other % 4 == 3 else 5
        assert not tuple(output_windows(input_product, 3, cap * ABUNDANCE(other**next_exponent), caps))
        external = (other**4 + 1) // 2
        assert gcd(external, seed * donor * other) == 1
        assert all(output % external for output in
                   output_windows(input_product, 3, cap * ABUNDANCE(other**4), caps))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](FIXED, FACTOR)
    remaining_input = {p: e for p, e in incoming.items() if p not in FIXED}
    caps = {p: e - incoming[p] for p, e in FIXED.items()}
    target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in FIXED.items())
    width = 19 - len(FIXED)
    assert (target, width) == (Fraction(476_782_592, 476_211_079), 13)
    assert remaining_input == {19: 1, 61: 1, SEED: 2}
    assert caps == {3: 0, 5: 0, 7: 0, 11: 2, 13: 1, 37: 1}

    for lone_input in (1, 19, 61, 19 * 61):
        assert all(not tuple(output_windows(lone_input, k, target, caps)) for k in range(1, width + 1))
    assert (SEED**2 + 1) // 2 == 205_441 and FACTOR(205_441) == {205_441: 1}
    assert ABUNDANCE(SEED**4) * ABUNDANCE(2 * SEED**2 - 1) < Fraction(SEED**2 + 3, SEED**2)
    assert FIRST_RETURN == 487**2 and 487**2 % SEED == SEED - 1
    for value in range(2 * SEED - 1, FIRST_RETURN, 2 * SEED):
        if value % 4 == 1:
            factors = FACTOR(value)
            assert len(factors) != 1 or next(iter(factors.values())) == 1

    expected = {3: (15, 33, 159_755), 4: (7, 27, 167_254), 5: (4, 29, 116_541),
                6: (2, 25, 548_205), 9: (1, 1_771, 50_253_012_692)}
    results = {}
    for cost in range(3, width + 1):
        outputs = tuple(output_windows(SEED**2, cost, target, caps))
        if not outputs:
            continue
        searches = [exclude_multivertex_source(cost, output, FIXED, SEED, 2, 4, FIRST_RETURN)
                    for output in outputs]
        results[cost] = len(outputs), sum(visits for visits, _ in searches), max(limit for _, limit in searches)
    assert results == expected, results
    verify_small_sources(SEED, 2, 4, caps)
    print('The only source with input 641² is the singleton with output 205441.')
    print(f'Excluded {sum(n for n, _, _ in results.values())} multi-row targets in '
          f'{sum(n for _, n, _ in results.values()):,} states.')

    fixed_next = FIXED | {SEED: 2}
    successor = 205_441
    target_next = target / ABUNDANCE(SEED**2)
    caps_next = caps | {SEED: 0}
    incoming_next = ORDERED['TWO_SIMPLE']['incoming_for'](fixed_next, FACTOR)
    assert {p: e for p, e in incoming_next.items() if p not in fixed_next} == {19: 1, 61: 1, successor: 1}
    assert target_next == Fraction(238_391_296, 238_106_119)
    assert ABUNDANCE(successor**2) * ABUNDANCE(2 * successor - 1) < Fraction(successor + 3, successor)
    expected_next = {3: (7, 16, 58_697), 4: (4, 14, 67_900),
                     5: (2, 14, 78_916), 8: (1, 199, 31_433_530)}
    results_next = {}
    for cost in range(3, width):
        outputs = tuple(output_windows(successor, cost, target_next, caps_next))
        if not outputs:
            continue
        searches = [exclude_multivertex_source(cost, output, fixed_next, successor, 1, 2, 2 * successor - 1)
                    for output in outputs]
        results_next[cost] = len(outputs), sum(visits for visits, _ in searches), max(limit for _, limit in searches)
    assert results_next == expected_next, results_next
    verify_small_sources(successor, 1, 2, caps_next)
    print(f'After removing the singleton, excluded {sum(n for n, _, _ in results_next.values())} targets '
          f'with only input 205441 in {sum(n for _, n, _ in results_next.values()):,} states.')


if __name__ == '__main__':
    verify()
