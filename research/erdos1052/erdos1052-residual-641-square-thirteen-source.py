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
SUCCESSOR_32 = (2168884115355594539309079138182266267777,
                152121500614160256081164637411288459963155618447233)
POCKLINGTON_FACTORS = {
    632142937: (45491,),
    164060954242503853059883: (632142937, 261577),
    2168884115355594539309079138182266267777: (164060954242503853059883,),
    8562282393323: (109433, 12907),
    7569057635697533: (8562282393323,),
    292047559129397: (34962541,),
    152121500614160256081164637411288459963155618447233: (7569057635697533, 292047559129397),
}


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


def exclude_multivertex_source(width, output, fixed, seed, input_exponent, seed_floor, first_return, peers):
    """Replay a putative multi-row source with the given external inputs."""
    inputs = Counter({seed: input_exponent} | dict.fromkeys(peers, 1))
    outside = fixed.keys() | ({19, 61} - set(peers))
    floors = dict.fromkeys(peers, 4) | {seed: seed_floor}
    return exclude_rows(width, inputs, FACTOR(output), outside, floors, (seed, first_return))


def exclude_rows(width, inputs, outgoing, outside, floors, return_seed=None, *,
                 successor_coprime=105, least_exponent=first_exponent, return_floors=None,
                 residue_bound=False, residue_return_floors=None, ordinary_floor=None, row_allowed=None):
    inputs = Counter(inputs)
    target = Fraction(2**width * prod(p**e for p, e in outgoing.items()),
                      prod(p**e for p, e in inputs.items()))
    visits = largest_limit = 0
    if return_floors is not None:
        assert return_seed is not None and len(return_floors) >= 3 and return_seed[1] == return_floors[0]
        return_patterns = ((), ((1,),), ((2,), (1, 1)), ((3,), (2, 1), (1, 1, 1)))
    if residue_return_floors is not None:
        assert residue_bound and return_floors is not None and len(residue_return_floors) >= len(return_floors)

    def return_limit(remaining, rows, last, patterns, residue_floor):
        bound = last
        for pattern in patterns:
            donor_floors = tuple(return_floors[copies - 1] for copies in pattern)
            if residue_floor is None or residue_return_floors is None:
                scenarios = (donor_floors,)
            else:
                scenarios = (donor_floors + (residue_floor,),)
                scenarios += tuple(donor_floors[:index]
                                   + (max(residue_floor, residue_return_floors[copies - 1]),)
                                   + donor_floors[index + 1:] for index, copies in enumerate(pattern))
            for scenario in scenarios:
                if len(scenario) <= rows:
                    bound = max(bound, NEXT_LIMIT(remaining, rows, last, scenario))
        return bound

    def visit(remaining, rows, last, occupied, incoming, exterior, numerator, denominator):
        nonlocal visits, largest_limit
        visits += 1
        if remaining == 1:
            assert rows != 0 or incoming != occupied or exterior != outgoing
            return
        if remaining < 1 or rows < 1:
            return
        mandatory = {p: max(e, floors.get(p, 2)) for p, e in incoming.items() if p not in occupied}
        optional = rows - len(mandatory)
        if optional < 0:
            return
        starts = {p: least_exponent(p, e) for p, e in mandatory.items()}
        if None in starts.values():
            return
        forbidden = outside | outgoing.keys() | occupied.keys()
        row_floors = sorted(p**e for p, e in starts.items())
        residue_floor = None
        if residue_bound and ((remaining.numerator >> rows) * remaining.denominator) % 4 == 3:
            # The odd successor product is 3 mod 4. Some row must be 5 mod 8,
            # so its base is 5 mod 8 and its repeated exponent is odd.
            residue_floor = ORDERED['least_five_mod_eight_row'](last, forbidden, incoming, floors)
            if any(p % 8 == 5 for p in starts):
                row_floors[-1] = max(residue_floor, row_floors[-1])
            elif optional:
                row_floors.append(residue_floor)
            else:
                return
        limit = NEXT_LIMIT(remaining, rows, last, row_floors)
        if ordinary_floor is not None and not any(p not in inputs and p**e >= ordinary_floor
                                                  for p, e in occupied.items()):
            # This reserved row is distinct from the original input bases.
            seed_floors = tuple(p**e for p, e in starts.items() if p in inputs)
            if len(seed_floors) >= rows:
                return
            limit = min(limit, NEXT_LIMIT(remaining, rows, last, (*seed_floors, ordinary_floor)))
        if return_seed is not None:
            seed, first_return = return_seed
            missing = occupied.get(seed, floors[seed]) - incoming[seed]
            if missing > 0 and return_floors is None:
                # Some future row must return at least one factor of the seed.
                limit = min(limit, NEXT_LIMIT(remaining, rows, last, (first_return,)))
            elif missing > 0:
                # The remaining suppliers must be able to allocate this many
                # copies. Keep the largest bound among their possible partitions.
                patterns = return_patterns[min(3, missing)]
                limit = min(limit, return_limit(remaining, rows, last, patterns, residue_floor))
                copies = min(len(return_floors), (missing + rows - 1) // rows)
                if copies > 1:
                    limit = min(limit, return_limit(remaining, rows, last, ((copies,),), residue_floor))
        if limit <= last:
            return
        largest_limit = max(largest_limit, limit)
        saturated = {p for p, e in occupied.items() if incoming[p] == e}
        recipients = (mandatory.keys() | occupied.keys() | outgoing.keys()) - saturated
        exterior_limits = tuple(p**(cap - exterior[p] + 1) for p, cap in outgoing.items())

        def try_value(value, prime, exponent):
            if not last < value <= limit or value % 4 != 1 or prime in forbidden:
                return
            if exponent < max(floors.get(prime, 2), incoming[prime]):
                return
            if row_allowed is not None and not row_allowed(prime, exponent, rows):
                return
            left = remaining / ABUNDANCE(value)
            if left < 1 or ((left == 1) != (rows == 1)):
                return
            successor = (value + 1) // 2
            if gcd(successor, successor_coprime) > 1 or any(successor % p == 0 for p in saturated):
                return
            if any(successor % limit == 0 for limit in exterior_limits):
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
            primes = ((p, least_exponent(p, mandatory.get(p, 2)))
                      for p in ORDERED['prime_sieve'](root.bit_length()) if p <= root and p not in forbidden)
        for prime, exponent in primes:
            if exponent is None:
                continue
            step = 2 if prime % 4 == 3 or (successor_coprime % 3 == 0 and prime % 3 == 2) else 1
            value = prime**exponent
            while value <= limit:
                try_value(value, prime, exponent)
                exponent += step
                value *= prime**step

    visit(target, width, 1, {}, inputs, Counter(),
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


def source_replays(fixed, seed, input_exponent, seed_floor, first_return, peers, target, caps, costs):
    input_product = seed**input_exponent * prod(peers)
    results = {}
    for cost in costs:
        outputs = tuple(output_windows(input_product, cost, target, caps))
        if not outputs:
            continue
        searches = [exclude_multivertex_source(cost, output, fixed, seed, input_exponent,
                                               seed_floor, first_return, peers) for output in outputs]
        results[cost] = len(outputs), sum(visits for visits, _ in searches), max(limit for _, limit in searches)
    return results


def complement_replays(fixed, seed, input_exponent, target, caps, width):
    source_input = seed**input_exponent * 19 * 61
    outside = fixed.keys() | {seed, 19, 61}
    results = {}
    for source_size in range(9, width):
        outputs = tuple(output_windows(source_input, source_size, target, caps))
        remaining = width - source_size
        searches = []
        for output in outputs:
            emission = Counter(FACTOR(output))
            inputs = Counter({p: e for p, e in emission.items() if p not in fixed})
            if inputs.keys() & outside or len(inputs) > remaining:
                continue
            outgoing = Counter({p: e - emission[p] for p, e in caps.items() if e > emission[p]})
            # The full residual replay already excluded the row 31².
            searches.append(exclude_rows(remaining, inputs, outgoing, outside, {31: 4}))
        results[source_size] = (len(outputs), len(searches), sum(visits for visits, _ in searches),
                                max(limit for _, limit in searches))
    return results


def verify_proper_sources(fixed, seed, input_exponent, seed_floor, first_return, target, caps, width):
    expected = {
        (641, (19,)): (529, 3_712, 998_003_373),
        (641, (61,)): (1_703, 80_740, 1_634_578_929_390),
        (641, (19, 61)): (15_700, 57_228, 111_220_537_144),
        (205_441, (19,)): (264, 1_300, 601_497_253),
        (205_441, (61,)): (847, 17_700, 6_409_887_256_124),
        (205_441, (19, 61)): (7_819, 30_313, 189_999_222_969),
    }
    for peers, costs in (((19,), range(3, width)), ((61,), range(3, width)), ((19, 61), range(4, 9))):
        replay = source_replays(fixed, seed, input_exponent, seed_floor, first_return, peers, target, caps, costs)
        count = sum(outputs for outputs, _, _ in replay.values())
        states = sum(visits for _, visits, _ in replay.values())
        largest = max(limit for _, _, limit in replay.values())
        assert (count, states, largest) == expected[seed, peers], (seed, peers, replay)
        print(f'Seed {seed} with other inputs {peers}: excluded {count:,} targets in {states:,} states.', flush=True)
    replay = complement_replays(fixed, seed, input_exponent, target, caps, width)
    expected_complements = {
        641: {9: (256, 239, 775, 7_526_278), 10: (126, 118, 197, 2_557_830),
              11: (63, 56, 56, 77_600), 12: (33, 13, 13, 0)},
        205_441: {9: (126, 118, 197, 2_557_830), 10: (63, 56, 56, 77_600), 11: (33, 13, 13, 0)},
    }
    assert replay == expected_complements[seed], (seed, replay)
    count = sum(outputs for outputs, _, _, _ in replay.values())
    checked = sum(candidates for _, candidates, _, _ in replay.values())
    print(f'Seed {seed}: excluded complements for {count:,} proper-source targets ({checked:,} replays).', flush=True)


@cache
def certify_prime(prime):
    factors = POCKLINGTON_FACTORS.get(prime)
    if factors is None:
        assert FACTOR(prime) == {prime: 1}
        return
    divisor = prod(factors)
    assert 1 < divisor <= prime - 1 and (prime - 1) % divisor == 0 and divisor > isqrt(prime)
    assert pow(2, prime - 1, prime) == 1
    for factor in factors:
        certify_prime(factor)
        assert gcd(pow(2, (prime - 1) // factor, prime) - 1, prime) == 1


def known_successor(divisor):
    value = (SEED**divisor + 1) // 2
    if divisor == 32:
        assert value == prod(SUCCESSOR_32)
        for prime in SUCCESSOR_32:
            certify_prime(prime)
        return Counter(dict.fromkeys(SUCCESSOR_32, 1))
    witnesses = {
        8: {17: 3, 919_743_313: 5, 911_420_263_841: 3},
        16: {1153: 5, 23_315_203_713_889: 7, 50_947_140_610_241: 3, 296_558_338_967_393: 3},
    }.get(divisor)
    if witnesses is None:
        return FACTOR(value)
    assert prod(witnesses) == value
    for prime, witness in witnesses.items():
        # Every prime divisor of prime must give this witness order prime-1.
        # This certifies primality without trial division of the large factor.
        assert pow(witness, prime - 1, prime) == 1
        assert all(gcd(pow(witness, (prime - 1) // p, prime) - 1, prime) == 1 for p in FACTOR(prime - 1))
    return Counter(dict.fromkeys(witnesses, 1))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    incoming = Counter(ORDERED['TWO_SIMPLE']['incoming_for'](FIXED, FACTOR))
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
    results = source_replays(FIXED, SEED, 2, 4, FIRST_RETURN, (), target, caps, range(3, width + 1))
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
    results_next = source_replays(fixed_next, successor, 1, 2, 2 * successor - 1, (),
                                  target_next, caps_next, range(3, width))
    assert results_next == expected_next, results_next
    verify_small_sources(successor, 1, 2, caps_next)
    print(f'After removing the singleton, excluded {sum(n for n, _, _ in results_next.values())} targets '
          f'with only input 205441 in {sum(n for _, n, _ in results_next.values()):,} states.')
    verify_proper_sources(FIXED, SEED, 2, 4, FIRST_RETURN, target, caps, width)
    verify_proper_sources(fixed_next, successor, 1, 2, 2 * successor - 1, target_next, caps_next, width - 1)
    full_output = prod(p**e for p, e in caps_next.items())
    assert full_output == 58_201
    result = exclude_multivertex_source(width - 1, full_output, fixed_next, successor, 1, 2,
                                        2 * successor - 1, (19, 61))
    assert result == (66_627, 1_231_518_426_605), result
    print('The full component after removing 641² fails in 66,627 states.')
    floors = {17: 6, 19: 4, 31: 4, 61: 4}
    first = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))['first_exponent']
    for exponent, expected in ((4, (5_827, 19_650_539_783)), (6, (5_824, 17_331_086_323))):
        result = ORDERED['branch'](FIXED | {SEED: exponent}, floors, FACTOR, first)
        assert result == expected, (exponent, result)
    for divisor, minimum, expected in ((2, 10, (26_020, 2_009_529_079_238)),
                                       (4, 12, (5_826, 19_276_583_208)),
                                       (8, 8, (1_634, 2_600_056_970)),
                                       (16, 16, (254, 50_448_045)),
                                       (32, 32, (5_824, 16_015_771_628))):
        # If the exponent is an odd multiple of divisor, every factor
        # of this odd successor is mandatory, even in the relaxed replay.
        supplied = known_successor(divisor)
        result = ORDERED['branch'](FIXED, floors, FACTOR, first,
                                   relaxed_row=(SEED, minimum), known_successor=supplied)
        assert result == expected, (divisor, result)
    # Divisibility by 64 forces each recipient prime to be 1 modulo 128.
    # The other twelve rows include 19 and 61, so at most ten qualify.
    minimum_value = 858_595_067_816_644_669
    assert all(p % 128 != 1 for p in FIXED.keys() | {19, 61})
    assert 2 * (minimum_value - 1)**10 < SEED**64 + 1
    result = ORDERED['branch'](FIXED, floors, FACTOR, first,
                               relaxed_row=(SEED, 64), anonymous_row=(minimum_value, 128))
    assert result == (47_833, 1_607_624_015_914), result
    print('The pair (13, 37) has no residual: the last exponent class fails in 47,833 states.')


if __name__ == '__main__':
    verify()
