"""Replay exact bounded-prefix exclusions for the D=4033 residual."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import cache, lru_cache
from heapq import merge
from itertools import chain
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
from sys import argv
from typing import NamedTuple


PREFIX_LIMIT = 100_000
FACTOR_LIMIT = 150_000_000
SEGMENT_SIZE = 32_768
SEGMENT_LIMIT = 20_000_000
SEGMENT_FACTOR_LIMIT = 50_000_000_000
MASS_SCALE = 1 << 52
MINIMUM_EXPONENTS = {37: 3, 109: 4}

SEGMENTED_EXCLUSIONS = (
    (67, 2083), (67, 2137), (67, 2251), (67, 2293), (67, 2593), (67, 2707),
    (67, 2797), (67, 2803), (73, 1621), (73, 1657), (73, 1681),
)
LARGE_SEGMENT_EXCLUSIONS = ((67, 1873), (67, 1933), (67, 2017), (73, 1321), (73, 1381), (73, 1453))
FIVE_REPEAT_EXCLUSIONS = ((67, 1531), (67, 1597), (67, 1621), (67, 1627), (67, 1657), (67, 1681), (67, 1723),
                          (67, 1753), (67, 1801), (73, 631), (73, 691), (73, 787), (73, 823), (73, 967), (73, 1051),
                          (73, 1213), (73, 1237), (73, 1297))
FIVE_REPEAT_BATCHES = (
    (FIVE_REPEAT_EXCLUSIONS, 100_000_000),
    (((73, 1201),), 250_000_000),
    (((73, 1033),), 300_000_000),
    (((73, 1153),), 700_000_000),
)
SIX_REPEAT_EXCLUSION = (73, 1093)
SEGMENTED_EXCLUSIONS_AFTER_121 = (
    (121, 157, 1297), (121, 157, 1381), (121, 157, 1453), (121, 157, 1657), (121, 157, 1681),
    (121, 157, 1873), (121, 193, 541), (121, 193, 673), (121, 241, 421), (121, 241, 457),
    (121, 241, 577), (121, 241, 613), (121, 241, 661), (121, 277, 313), (121, 277, 361),
)
LARGE_SEGMENT_EXCLUSIONS_AFTER_121 = ((121, 157, 1621), (121, 157, 1753))
FOURTH_EXCLUSIONS_AFTER_121_157 = (
    (121, 157, 1153, 18757), (121, 157, 1153, 18793), (121, 157, 1153, 19237),
    (121, 157, 1153, 19321), (121, 157, 1153, 19441), (121, 157, 1153, 24841),
    (121, 157, 1153, 25237), (121, 157, 1153, 25321), (121, 157, 1153, 27697),
    (121, 157, 1153, 30517), (121, 157, 1153, 31153), (121, 157, 1153, 36241),
    (121, 157, 1201, 11497), (121, 157, 1201, 11701), (121, 157, 1201, 13297),
    (121, 157, 1201, 13381), (121, 157, 1201, 19861), (121, 157, 1213, 10453),
    (121, 157, 1213, 10657), (121, 157, 1213, 11317), (121, 157, 1213, 11617),
    (121, 157, 1213, 15913),
    (121, 157, 1237, 9013), (121, 157, 1237, 11617),
    (121, 157, 1321, 6121), (121, 157, 1321, 6133),
)
EIGHT_REPEAT_EXCLUSIONS = ((121, 157, 1201, 11617), (121, 157, 1237, 8893), (121, 157, 1321, 6241))
NINE_REPEAT_EXCLUSIONS = ((121, 157, 1153, 18637), (121, 157, 1213, 10357))
EIGHT_REPEAT_EXCLUSIONS_AFTER_121_241 = (
    (121, 241, 361, 2797), (121, 241, 361, 2857), (121, 241, 361, 2917), (121, 241, 361, 3061),
    (121, 241, 361, 3481), (121, 241, 361, 3517), (121, 241, 361, 3721), (121, 241, 361, 3733),
    (121, 241, 361, 4177), (121, 241, 361, 4513), (121, 241, 361, 4933),
    (121, 241, 397, 1657), (121, 241, 397, 1681), (121, 241, 397, 1753),
    (121, 241, 397, 2293), (121, 241, 397, 2557), (121, 241, 397, 2917),
)


class Component(NamedTuple):
    value: int
    base: int
    exponent: int
    cost: int


def abundance(value):
    return Fraction(value + 1, value)


def verify_strong_connectivity(residual):
    """Exclude a proper source component in the residual successor graph."""
    transfer = residual["TRANSFER"]
    target = residual["TARGET"]
    reserved_product = prod(residual["RESERVED"])

    # A source component must contain both seed bases. If it contains only
    # 109, the abundance must be 110/109, forcing the lone power 109 itself.
    assert [int(seed * target) for seed in (1, 37, 109)] == [1, 37, 110]
    assert MINIMUM_EXPONENTS[109] > 1
    numerators = [numerator for numerator in range(transfer + 1, (transfer * target).numerator)
                  if numerator % 8 == 0 and gcd(numerator, reserved_product) == 1]
    assert numerators == [4048, 4064, 4072]

    seed_upper = prod(abundance(prime**exponent) for prime, exponent in MINIMUM_EXPONENTS.items())
    # At dyadic cost three, both seed powers and a 109 supplier use all slots.
    assert seed_upper * abundance(7411) < Fraction(4072, transfer)
    # At cost four, a supplier of cost >=2 also uses every remaining slot.
    inside = Fraction(4048, transfer)
    assert seed_upper * abundance(7411) < inside
    # For a cost-one supplier, bound the value of the sole fourth component.
    low = int(1 / (inside - 1)) + 1
    high = int(1 / (inside / (seed_upper * abundance(13297)) - 1))
    assert (low, high) == (269, 275)
    assert not any((value + 1) % 4 == 2 and gcd(value * (value + 1), reserved_product) == 1
                   for value in range(low, high + 1, 2))

    # At cost five, the least component cannot belong to either side.
    inside = Fraction(4064, transfer)
    assert max(inside, target / inside) < abundance(121)


def exact_small_count(target, count, required, last):
    numerator, denominator = target.numerator, target.denominator
    difference = numerator - denominator
    if count == 1:
        single, remainder = divmod(denominator, difference)
        if not remainder:
            yield single
        return

    prime, exponent = next(iter(required.items()))
    # (difference*w - denominator)(difference*other - denominator)
    # equals numerator*denominator. Both factors are positive integers.
    cap = (numerator * denominator + denominator) // difference
    power = prime**exponent
    while power <= cap:
        if power > last and difference * power > denominator:
            other, remainder = divmod(denominator * (power + 1), difference * power - denominator)
            if not remainder and other > last and power != other:
                yield min(power, other)
        power *= prime


def forced_choices(required, low, high):
    for prime, exponent in sorted(required.items()):
        power = prime**exponent
        while power < low:
            power *= prime
        while power <= high:
            yield power
            power *= prime


def smooth_choices(bases, low, high, width):
    """Enumerate possible successors for the sole optional base."""
    def walk(index, odd_part):
        if index == len(bases):
            for cost in range(1, width + 1):
                value = (odd_part << cost) - 1
                if value > high:
                    break
                if value >= low:
                    yield value
            return
        prime, cap = bases[index]
        exponent = 0
        while odd_part <= (high + 1) // 2 and (cap is None or exponent <= cap):
            yield from walk(index + 1, odd_part)
            odd_part *= prime
            exponent += 1

    yield from walk(0, 1)


def even_total_count_parity(remaining, used, supplied):
    """The remaining count makes the total residual component count even."""
    return len(used) % 2


def least_periodic_power(base, exponent, low, excluded_product, period, parity=None):
    """Find a power satisfying the explicit periodic successor exclusions."""
    if parity is None:
        step, trials = base, period
    else:
        exponent += (parity - exponent) % 2
        step, trials = base * base, period // 2
    value = base**exponent
    while value < low:
        value *= step
    for _ in range(trials):
        if gcd(value + 1, excluded_product) == 1:
            return value
        value *= step
    return None


def verify_prefixes(starts, residual, primes_below, factor_counts, limit, prefix_length=None, *,
                    segment_limit=None, factor_limit=FACTOR_LIMIT, require_strong=False, minimum_repeated=4,
                    unit_cost_only=False, certified_exclusions=frozenset(),
                    minimum_exponents=MINIMUM_EXPONENTS, count_parity=even_total_count_parity):
    """Replay closures from individual starts or fixed increasing prefixes.

    Each mandatory repeated base receives one incoming unit from the binary group.
    The parity callback may return None when a prefix imposes no count parity.
    MASS_EXCLUDED_SUCCESSORS may list additional odd primes known to be
    absent from every successor of a component extending a starting prefix.
    """
    avoids_reserved, twos = residual["avoids_reserved"], residual["twos"]
    target, cost = residual["TARGET"], residual["COST"]
    reserved = residual["RESERVED"]
    reserved_product = prod(reserved)
    mass_excluded = set(reserved) | set(residual.get("MASS_EXCLUDED_SUCCESSORS", ()))
    mass_excluded_product = prod(mass_excluded)
    exponent_period = lcm(2, *(prime - 1 for prime in mass_excluded))
    assert residual["SMALL_SIMPLE_LIMIT"] < limit <= factor_limit
    assert len(minimum_exponents) <= minimum_repeated <= cost

    if segment_limit is not None:
        trial_primes = (2, *primes_below(isqrt(factor_limit) + 1))
        small_divisors = trial_primes[:168]

        @cache
        def exact_factors(value):
            assert 0 < value <= factor_limit
            factors = {}
            for prime in trial_primes:
                if prime * prime > value:
                    break
                while value % prime == 0:
                    factors[prime] = factors.get(prime, 0) + 1
                    value //= prime
            if value > 1:
                factors[value] = factors.get(value, 0) + 1
            return factors
    else:
        exact_factors = factor_counts

    def allows_atom(value):
        # A strongly connected graph has no vertex with a purely dyadic successor.
        return (value % 2 == 1 and (not unit_cost_only or value % 4 == 1)
                and avoids_reserved(value) and (not require_strong or bool(value & (value + 1))))

    def component(value, base, exponent):
        return Component(value, base, exponent, twos(value + 1))

    def least_bound_power(base, exponent, low, parity=None):
        # The exact atom predicate need not be periodic and can only
        # constrain candidate enumeration, not the abundance bound.
        return least_periodic_power(base, exponent, low, mass_excluded_product, exponent_period, parity)

    restricted_successors = {}

    @cache
    def successors(atom):
        if atom in restricted_successors:
            return restricted_successors[atom]
        return exact_factors((atom.value + 1) >> atom.cost)

    def is_perfect_power(value):
        root = isqrt(value)
        if root * root == value:
            return True
        bits = value.bit_length()
        for exponent in primes_below(bits + 1):
            low, high = 2, 1 << ((bits + exponent - 1) // exponent)
            while low <= high:
                root = (low + high) // 2
                power = root**exponent
                if power == value:
                    return True
                if power < value:
                    low = root + 1
                else:
                    high = root - 1
        return False

    def certified_prime(value):
        remainder = value - 1
        divisors = set()
        for prime in small_divisors:
            while remainder % prime == 0:
                divisors.add(prime)
                remainder //= prime
        if remainder <= factor_limit:
            divisors.update(exact_factors(remainder))
            remainder = 1
        known_part = (value - 1) // remainder
        if known_part * known_part <= value:
            return False
        # A Pocklington witness for each prime in known_part forces
        # every prime divisor of value to be 1 modulo known_part.
        witnesses = [base for base in range(2, 20) if pow(base, value - 1, value) == 1]
        return all(any(gcd(pow(base, (value - 1) // prime, value) - 1, value) == 1
                       for base in witnesses)
                   for prime in divisors)

    def capped_atoms(value, required, used, count, repeated_only):
        """Check exact candidates beyond the factorisation cap using their support."""
        assert count - len(required) in (0, 1)
        if not allows_atom(value):
            return
        known = required.keys() | used.keys()
        base = next((p for p in known if value % p == 0), None)
        if base is None and len(required) < count:
            base = next((p for p in small_divisors if value % p == 0), None)
        slots = count - len(required) - (base not in required)
        if slots < 0 or base in used:
            return
        if base is not None:
            quotient, exponent = value, 0
            while quotient % base == 0:
                quotient //= base
                exponent += 1
            if quotient != 1 or exponent < required.get(base, 2 if repeated_only else 1):
                return
            atom = component(value, base, exponent)
        elif (repeated_only or pow(2, value - 1, value) != 1) and not is_perfect_power(value):
            return

        quotient = (value + 1) >> twos(value + 1)
        factors = {}
        for destination in known:
            while quotient % destination == 0:
                factors[destination] = factors.get(destination, 0) + 1
                quotient //= destination
        if quotient != 1 and not slots:
            return
        if base is None and not repeated_only and certified_prime(value):
            atom = component(value, value, 1)
            base = value
        if base is None:
            yield None
            return
        if quotient > factor_limit:
            divisor = next((p for p in small_divisors if quotient % p == 0), None)
            if divisor is None:
                if not certified_prime(quotient):
                    yield None
                    return
                factors[quotient] = 1
            else:
                exponent = 0
                while quotient % divisor == 0:
                    quotient //= divisor
                    exponent += 1
                if quotient != 1:
                    return
                factors[divisor] = exponent
        elif quotient != 1:
            extra = exact_factors(quotient)
            if len(extra) != 1:
                return
            factors.update(extra)
        restricted_successors[atom] = factors
        yield atom

    initial_atoms = []
    for prime in primes_below(limit + 1):
        if prime in reserved:
            continue
        exponent = minimum_exponents.get(prime, 1)
        value = prime**exponent
        while value <= limit:
            if value > residual["SMALL_SIMPLE_LIMIT"] and allows_atom(value):
                initial_atoms.append(component(value, prime, exponent))
            value *= prime
            exponent += 1
    atoms = sorted(initial_atoms, key=lambda atom: atom.value)
    values = [atom.value for atom in atoms]
    by_value = {atom.value: atom for atom in atoms}
    repeated_atoms = [atom for atom in atoms if atom.exponent > 1]
    repeated_values = [atom.value for atom in repeated_atoms]
    cost_one_atoms = [atom for atom in atoms if atom.cost == 1]
    cost_one_values = [atom.value for atom in cost_one_atoms]
    cost_one_repeated = [atom for atom in cost_one_atoms if atom.exponent > 1]
    cost_one_repeated_values = [atom.value for atom in cost_one_repeated]

    if segment_limit is not None:
        assert limit < segment_limit <= factor_limit
        marking_primes = tuple(primes_below(isqrt(segment_limit) + 1))
        cost_lists = {}
        for atom in atoms:
            cost_lists.setdefault(atom.cost, []).append(atom.value)

        def mass(value):
            return (MASS_SCALE + value) // (value + 1)

        @lru_cache(maxsize=50_000)
        def required_masses(base, exponent, low):
            # The dyadic cost is one for even exponents and v2(base+1) for odd ones.
            masses = []
            for parity, charge in ((0, 1), (1, twos(base + 1))):
                value = least_bound_power(base, exponent, low, parity)
                if value is not None:
                    masses.append((charge, mass(value)))
            return tuple(masses)

        @lru_cache(maxsize=28_000)
        def free_masses(low, budget, slots):
            # Treat unidentified large components as best-case cost-one options.
            large = mass(max(low, limit + 1))
            table = [[large * min(charge, count) for count in range(slots + 1)]
                     for charge in range(budget + 1)]
            for charge in range(1, budget + 1):
                options = cost_lists.get(charge, ())
                start = bisect_left(options, low)
                for value in options[start:start + min(slots, budget // charge)]:
                    addition = mass(value)
                    for used in range(budget, charge - 1, -1):
                        for count in range(1, slots + 1):
                            table[used][count] = max(table[used][count], table[used - charge][count - 1] + addition)
            return tuple(row[-1] for row in table)

        def mass_upper(required, low, width, count):
            free = free_masses(low, width, count - len(required))
            at_cost = [0] + [-1] * width
            for base, exponent in required.items():
                next_at_cost = [-1] * (width + 1)
                for charge, bound in required_masses(base, exponent, low):
                    for used in range(charge, width + 1):
                        partial = at_cost[used - charge]
                        if partial >= 0:
                            next_at_cost[used] = max(next_at_cost[used], partial + bound)
                at_cost = next_at_cost
            return max((bound + free[width - used] for used, bound in enumerate(at_cost) if bound >= 0), default=0)

        @lru_cache(maxsize=32)
        def segment_primes(start):
            length = min(SEGMENT_SIZE, segment_limit - start + 1)
            marked = bytearray(b"\x01") * length
            for prime in marking_primes:
                if prime * prime >= start + length:
                    break
                offset = max(prime * prime, (start + prime - 1) // prime * prime) - start
                if offset < length:
                    marked[offset::prime] = b"\x00" * ((length - 1 - offset) // prime + 1)
            # primes_below supplies only odd marking primes.
            return tuple(start + offset for offset in range(1 - start % 2, length, 2)
                         if marked[offset] and start + offset > 2)

        def segment_atoms(low, high, repeated_only):
            def primes():
                start = low // SEGMENT_SIZE * SEGMENT_SIZE
                for block in range(start, high + 1, SEGMENT_SIZE):
                    for prime in segment_primes(block):
                        if (low <= prime <= high and prime not in reserved
                                and prime not in minimum_exponents and allows_atom(prime)):
                            yield component(prime, prime, 1)

            powers = []
            for prime in marking_primes:
                if prime * prime > high:
                    break
                if prime in reserved:
                    continue
                exponent = max(2, minimum_exponents.get(prime, 1))
                value = prime**exponent
                while value < low:
                    value *= prime
                    exponent += 1
                while value <= high:
                    if allows_atom(value):
                        powers.append(component(value, prime, exponent))
                    value *= prime
                    exponent += 1
            key = lambda atom: atom.value
            simple = () if repeated_only else primes()
            yield from merge(simple, sorted(powers, key=key), key=key)

    @cache
    def admissible_large_atom(value):
        assert value <= factor_limit
        if not allows_atom(value):
            return None
        factorisation = exact_factors(value)
        if len(factorisation) != 1:
            return None
        base, exponent = next(iter(factorisation.items()))
        if base in reserved or exponent < minimum_exponents.get(base, 1):
            return None
        return component(value, base, exponent)

    @cache
    def least_power(prime, exponent, low, cost_one=False):
        even_only = cost_one and twos(prime + 1) != 1
        return least_bound_power(prime, exponent, low, 0 if even_only else None)

    def upper_abundance(required, occupied, count, low, repeats, cost_one):
        upper = Fraction(1)
        for prime, exponent in required.items():
            value = least_power(prime, exponent, low, cost_one)
            if value is None:
                return Fraction(0)
            upper *= abundance(value)
        remaining = count - len(required)
        # Allow every non-mandatory-seed base in required to be repeated.
        # This can weaken the upper bound when it is actually simple.
        extra_repeated = max(0, repeats - len(required.keys() - minimum_exponents.keys()))
        if extra_repeated > remaining:
            return Fraction(0)
        # A value can be used in both relaxations above. An unlisted value
        # cannot have more abundance than a component at the cutoff.
        ordinary = (cost_one_atoms, cost_one_values) if cost_one else (atoms, values)
        repeated = ((cost_one_repeated, cost_one_repeated_values) if cost_one
                    else (repeated_atoms, repeated_values))
        for (catalogue, keys), slots in ((ordinary, remaining - extra_repeated), (repeated, extra_repeated)):
            for j in range(bisect_left(keys, low), len(catalogue)):
                if not slots:
                    break
                atom = catalogue[j]
                if atom.base not in required and atom.base not in occupied:
                    upper *= abundance(atom.value)
                    slots -= 1
            upper *= abundance(max(low, limit + 1))**slots
        return upper

    def extend(atom, used, supplied):
        enlarged = used | {atom.base: atom.exponent}
        incoming = supplied.copy()
        for prime, exponent in successors(atom).items():
            incoming[prime] = supplied.get(prime, 0) + exponent
        if any(incoming.get(prime, 0) > exponent for prime, exponent in enlarged.items()):
            return None
        return enlarged, incoming

    def can_connect(used, supplied):
        # Each chosen base must reach an unchosen base and be reachable from
        # one. Only an unmet exponent can admit a future incoming edge.
        edges = {p: successors(component(p**e, p, e)).keys() for p, e in used.items()}
        outward = {p for p, targets in edges.items() if not targets <= used.keys()}
        inward = {p for p, e in used.items() if supplied.get(p, 0) < e}
        for _ in used:
            outward.update(p for p, targets in edges.items() if targets & outward)
            inward.update(q for p in tuple(inward) for q in edges[p] if q in used)
        return len(outward) == len(inward) == len(used)

    def has_open_branch(prefix):
        visited = 0
        open_prefixes = []

        def visit(remaining, width, last, used, supplied, repeats):
            nonlocal visited
            visited += 1
            if certified_exclusions and tuple(p**e for p, e in used.items()) in certified_exclusions:
                return False
            if remaining < 1:
                return False
            parity = count_parity(remaining, used, supplied)
            if remaining == 1:
                return width == 0 and repeats == 0 and parity in (None, 0) and supplied == used
            count = width if parity is None else width - (width - parity) % 2
            required = {p: e for p, e in supplied.items() if p not in used}
            missing_seeds = 0
            for p, exponent in minimum_exponents.items():
                if p not in used:
                    missing_seeds += 1
                    required[p] = max(required.get(p, 0), exponent)
            if not count or len(required) > count:
                return False
            maximum_cost = width
            if segment_limit is not None:
                minimum_count = max(len(required), repeats + missing_seeds)
                if parity is not None:
                    minimum_count += (parity - minimum_count) % 2
                if minimum_count > count:
                    return False
                maximum_cost -= max(1, minimum_count) - 1
            if require_strong and not can_connect(used, supplied):
                return False

            gap = remaining - 1
            low = max(last + 2, (gap.denominator + gap.numerator - 1) // gap.numerator)
            cost_one = segment_limit is not None and maximum_cost == 1
            # Every missing mandatory seed is also a repeated base.
            # If they fill the remaining slots with the other repeats,
            # simple primes cannot contribute to a completion.
            repeated_only = repeats + missing_seeds == count

            def enough_abundance(first):
                # If A is the remaining product, then 1 - 1/A <= sum 1/(w+1).
                # Use rounded-up integer masses, so this test stays exact.
                if segment_limit is not None and mass_upper(required, first, width, count) * remaining.numerator < (
                        (remaining.numerator - remaining.denominator) * MASS_SCALE):
                    return False
                return upper_abundance(required, used, count, first, repeats, cost_one) >= remaining

            if not enough_abundance(low):
                return False
            high = int(count * remaining / gap)
            def tighten_high(lower, upper):
                # The upper abundance decreases as the least future value rises.
                while lower < upper:
                    middle = (lower + upper + 1) // 2
                    if upper_abundance(required, used, count, middle, repeats, cost_one) >= remaining:
                        lower = middle
                    else:
                        upper = middle - 1
                return upper

            if high > 2 * low and len(required) >= count - 2:
                high = tighten_high(low, high)

            def exact_atoms(candidates):
                for value in sorted(candidates):
                    if not low <= value <= high:
                        continue
                    if segment_limit is not None and (value % 2 == 0 or twos(value + 1) > maximum_cost):
                        continue
                    if value > factor_limit:
                        if segment_limit is not None:
                            yield from capped_atoms(value, required, used, count, repeated_only)
                        elif gcd(value * (value + 1), reserved_product) == 1:
                            yield None
                        continue
                    atom = by_value.get(value) if value <= limit else admissible_large_atom(value)
                    if atom is not None:
                        yield atom

            if count == 1 or (count == 2 and required):
                candidates = exact_atoms(set(exact_small_count(remaining, count, required, last)))
            elif len(required) >= count - 1:
                possible = set(forced_choices(required, low, high))
                if len(required) == count - 1:
                    bases = [(p, None) for p in required]
                    bases += [(p, e - supplied.get(p, 0)) for p, e in used.items()
                              if e > supplied.get(p, 0)]
                    possible.update(smooth_choices(sorted(bases), low, high, width - len(required)))
                candidates = exact_atoms(possible)
            else:
                cut = max(low, limit + 1)
                if high >= cut and enough_abundance(cut):
                    if segment_limit is None:
                        return True
                    if high > segment_limit and enough_abundance(max(low, segment_limit + 1)):
                        return True
                    high = tighten_high(cut, min(high, segment_limit))
                else:
                    high = min(high, limit)
                catalogue, keys = (repeated_atoms, repeated_values) if repeated_only else (atoms, values)
                start = bisect_left(keys, low)
                end = bisect_right(keys, min(high, limit))
                candidates = catalogue[start:end]
                if high >= cut:
                    candidates = chain(candidates, segment_atoms(cut, high, repeated_only))

            for atom in candidates:
                if atom is None:
                    return True  # A potentially admissible value exceeded the factorisation limit.
                if repeated_only and atom.exponent == 1:
                    continue
                if atom.cost > maximum_cost or atom.base in used:
                    continue
                if atom.exponent < required.get(atom.base, 1):
                    continue
                extended = extend(atom, used, supplied)
                if extended is None:
                    continue
                enlarged, incoming = extended
                new_repeat = atom.base not in minimum_exponents and atom.exponent > 1
                if visit(remaining / abundance(atom.value), width - atom.cost, atom.value,
                         enlarged, incoming, max(0, repeats - new_repeat)):
                    if prefix_length is None or len(used) >= prefix_length:
                        return True
                    assert len(used) == prefix_length - 1, f"Unenumerated prefix after {prefix}"
                    open_prefixes.append(tuple(p**e for p, e in used.items()) + (atom.value,))
            return False

        assert prefix and all(a < b for a, b in zip(prefix, prefix[1:]))
        remaining, width = target, cost
        repeats = minimum_repeated - len(minimum_exponents)
        used = {}
        supplied = {p: 1 for p in minimum_exponents}
        for value in prefix:
            assert value <= factor_limit, (prefix, value, factor_limit)
            atom = by_value.get(value) if value <= limit else admissible_large_atom(value)
            if atom is None or atom.base in used or atom.cost > width:
                return False, visited, ()
            extended = extend(atom, used, supplied)
            if extended is None:
                return False, visited, ()
            used, supplied = extended
            remaining /= abundance(value)
            width -= atom.cost
            repeats = max(0, repeats - (atom.base not in minimum_exponents and atom.exponent > 1))
        possible = visit(remaining, width, prefix[-1], used, supplied, repeats)
        if prefix_length is not None:
            assert not possible, f"Unenumerated prefix after {prefix}"
        return possible or bool(open_prefixes), visited, tuple(open_prefixes)

    survivors = {}
    for start in starts:
        prefix = (start,) if isinstance(start, int) else start
        possible, visits, open_prefixes = has_open_branch(prefix)
        label = ", ".join(map(str, prefix))
        print(f"{label}: {'open' if possible else 'excluded'} ({visits:,} prefix states).", flush=True)
        if possible:
            survivors[start] = open_prefixes
    return survivors


def main():
    directory = Path(__file__).parent
    residual = run_path(str(directory / "erdos1052-residual-4033.py"))
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    prime_gaps = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    factor_counts, primes_below = binary["factor_counts"], prime_gaps["primes_below"]
    # Recheck the assumptions needed by the prefix search without running
    # the independent three-repeated-base interval search.
    assert binary["binary_group"](18, residual["TRANSFER"], set()) == residual["RESERVED"]
    residual["verify_mandatory_exponents"]()
    firsts = residual["check_least_component"](primes_below, factor_counts)
    if argv[1:2] == ["--segmented-prefixes"]:
        verify_strong_connectivity(residual)
        five_repeat_starts = tuple(start for batch, _ in FIVE_REPEAT_BATCHES for start in batch)
        exclusions = SEGMENTED_EXCLUSIONS + LARGE_SEGMENT_EXCLUSIONS + five_repeat_starts + (SIX_REPEAT_EXCLUSION,)
        starts = tuple(tuple(map(int, prefix.split(","))) for prefix in argv[2:]) or exclusions
        assert all(start in exclusions for start in starts), starts
        for batch, segment_cap, factor_cap in (
            (SEGMENTED_EXCLUSIONS, SEGMENT_LIMIT, SEGMENT_FACTOR_LIMIT),
            (LARGE_SEGMENT_EXCLUSIONS, 100_000_000, 1_000_000_000_000),
        ):
            selected = [start for start in starts if start in batch]
            if selected:
                assert not verify_prefixes(selected, residual, primes_below, factor_counts, 1_500_000,
                                           segment_limit=segment_cap, factor_limit=factor_cap,
                                           require_strong=True)
        strengthened = [start for start in starts if start in five_repeat_starts]
        if strengthened:
            pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
            if any(start[0] == 67 for start in strengthened):
                residual["check_fifth_base_after_67"](pure["could_be_prime"], factor_counts)
            if (73, 1297) in strengthened:
                residual["check_fifth_base_after_73_1297"](pure["could_be_prime"], factor_counts)
            standalone_seconds = (631, 691, 823, 967)
            for second in standalone_seconds:
                if (73, second) in strengthened:
                    fifth = run_path(str(directory / f"erdos1052-residual-4033-fifth-73-{second}.py"))
                    fifth["verify"]()
            other_73 = [second for first, second in strengthened
                        if first == 73 and second not in (*standalone_seconds, 1297)]
            if other_73:
                fifth_after_73 = run_path(str(directory / "erdos1052-residual-4033-fifth-73.py"))
                fifth_after_73["verify"](tuple(other_73))
            for batch, segment_cap in FIVE_REPEAT_BATCHES:
                selected = [start for start in strengthened if start in batch]
                if selected:
                    assert not verify_prefixes(selected, residual, primes_below, factor_counts, 1_500_000,
                                               segment_limit=segment_cap, factor_limit=1_000_000_000_000,
                                               require_strong=True, minimum_repeated=5)
        if SIX_REPEAT_EXCLUSION in starts:
            sixth = run_path(str(directory / "erdos1052-residual-4033-sixth-73-1093.py"))
            sixth["replay_frontier"]()
            sixth["check_fixed_supports"]()
            sixth["check_variable_supports"]()
            assert not verify_prefixes([SIX_REPEAT_EXCLUSION], residual, primes_below, factor_counts, 1_500_000,
                                       segment_limit=300_000_000, factor_limit=1_000_000_000_000,
                                       require_strong=True, minimum_repeated=6)
        return
    if argv[1:] == ["--eighth-after-121-241-361"]:
        verify_strong_connectivity(residual)
        run_path(str(directory / "erdos1052-residual-4033-eighth-361.py"), run_name="__main__")
        start = (121, 241, 361)
        survivors = verify_prefixes([start], residual, primes_below, factor_counts, 1_500_000,
                                    prefix_length=4, require_strong=True, minimum_repeated=8)
        fourths = tuple(prefix[-1] for prefix in survivors[start])
        assert fourths == (2797, 2857, 2917, 3061, 3481, 3517, 3721, 3733, 4177, 4513, 4933)
        print(f"{start}: fourth component lies in {list(fourths)}.")
        return
    if argv[1:] == ["--fourth-after-121-157-1093"]:
        verify_strong_connectivity(residual)
        pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
        residual["check_seventh_base_after_121_157"](pure["could_be_prime"], factor_counts)
        start = (121, 157, 1093)
        survivors = verify_prefixes([start], residual, primes_below, factor_counts, 1_500_000,
                                    prefix_length=4, require_strong=True, minimum_repeated=7)
        fourths = tuple(prefix[-1] for prefix in survivors[start])
        assert (len(fourths), min(fourths), max(fourths)) == (862, 162601, 325453)
        print(f"{start}: {len(fourths)} fourth components in [{min(fourths)}, {max(fourths)}].")
        return
    if argv[1:] in (["--fourth-after-121-157"], ["--fourth-after-121-241"],
                    ["--segmented-fourth-after-121-157"], ["--segmented-fourth-after-121-241"]):
        verify_strong_connectivity(residual)
        pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
        if argv[1].endswith("-241"):
            residual["check_seventh_base_after_121_241_361"](pure["could_be_prime"], factor_counts)
            run_path(str(directory / "erdos1052-residual-4033-seventh-397.py"), run_name="__main__")
            expected = {
                (121, 241, 361): (2797, 2857, 2917, 3061, 3481, 3517, 3721, 3733, 4057, 4177, 4513, 4933),
                (121, 241, 397): (1657, 1681, 1753, 2293, 2557, 2917),
            }
        else:
            residual["check_seventh_base_after_121_157"](pure["could_be_prime"], factor_counts)
            expected = {
                (121, 157, 1153): (18637, 18757, 18793, 19237, 19321, 19441, 24841, 25237, 25321,
                                    27697, 30517, 31153, 36241),
                (121, 157, 1201): (11497, 11617, 11701, 13297, 13381, 19861),
                (121, 157, 1213): (10357, 10453, 10657, 11317, 11617, 15913),
                (121, 157, 1237): (8893, 9013, 11617),
                (121, 157, 1321): (6121, 6133, 6241),
            }
        survivors = verify_prefixes(expected, residual, primes_below, factor_counts, 1_500_000,
                                    prefix_length=4, require_strong=True, minimum_repeated=7)
        fourths = {start: tuple(prefix[-1] for prefix in frontier) for start, frontier in survivors.items()}
        assert fourths == expected
        for start, candidates in fourths.items():
            print(f"{start}: fourth component lies in {list(candidates)}.")
        if argv[1] == "--segmented-fourth-after-121-157":
            proven_prefixes = {prefix for frontier in survivors.values() for prefix in frontier}
            exclusions = FOURTH_EXCLUSIONS_AFTER_121_157 + EIGHT_REPEAT_EXCLUSIONS + NINE_REPEAT_EXCLUSIONS
            assert set(exclusions) == proven_prefixes
            assert not verify_prefixes(FOURTH_EXCLUSIONS_AFTER_121_157, residual, primes_below, factor_counts,
                                       1_500_000, segment_limit=200_000_000, factor_limit=500_000_000_000,
                                       require_strong=True, minimum_repeated=7)
            residual["check_eighth_base_after_121_157"](pure["could_be_prime"], factor_counts)
            run_path(str(directory / "erdos1052-residual-4033-eighth-1201.py"), run_name="__main__")
            assert not verify_prefixes(EIGHT_REPEAT_EXCLUSIONS, residual, primes_below, factor_counts,
                                       1_500_000, segment_limit=200_000_000, factor_limit=500_000_000_000,
                                       require_strong=True, minimum_repeated=8)
            residual["check_ninth_base_after_121_157"](pure["could_be_prime"], factor_counts, primes_below)
            assert not verify_prefixes(NINE_REPEAT_EXCLUSIONS, residual, primes_below, factor_counts, 1_500_000,
                                       segment_limit=200_000_000, factor_limit=500_000_000_000,
                                       require_strong=True, minimum_repeated=9)
            print("No continuation of the five tested third components after (121, 157) remains.")
        elif argv[1] == "--segmented-fourth-after-121-241":
            proven_prefixes = {prefix for frontier in survivors.values() for prefix in frontier}
            assert set(EIGHT_REPEAT_EXCLUSIONS_AFTER_121_241) <= proven_prefixes
            for third in (361, 397):
                run_path(str(directory / f"erdos1052-residual-4033-eighth-{third}.py"), run_name="__main__")
            tightened = verify_prefixes([(121, 241, 361)], residual, primes_below, factor_counts, 1_500_000,
                                        prefix_length=4, require_strong=True, minimum_repeated=8)
            assert {prefix for frontier in tightened.values() for prefix in frontier} == {
                prefix for prefix in EIGHT_REPEAT_EXCLUSIONS_AFTER_121_241 if prefix[:3] == (121, 241, 361)
            }
            assert not verify_prefixes(EIGHT_REPEAT_EXCLUSIONS_AFTER_121_241, residual, primes_below,
                                       factor_counts, 1_500_000, segment_limit=200_000_000,
                                       factor_limit=500_000_000_000, require_strong=True, minimum_repeated=8)
            remaining = proven_prefixes - set(EIGHT_REPEAT_EXCLUSIONS_AFTER_121_241) - {(121, 241, 361, 4057)}
            assert not remaining
            print("No continuation of (121, 241) remains.")
        return
    survivors = verify_prefixes(firsts, residual, primes_below, factor_counts, PREFIX_LIMIT)
    assert tuple(survivors) == (67, 73, 121, 157)
    assert not verify_prefixes([157], residual, primes_below, factor_counts, 1_500_000)
    print("Least residual component lies in [67, 73, 121].")
    verify_strong_connectivity(residual)
    print("The residual successor graph must be strongly connected.")
    if argv[1:] == ["--second-components"]:
        prefixes = verify_prefixes([67, 73, 121], residual, primes_below, factor_counts, 1_500_000,
                                   prefix_length=2)
        seconds = {first: tuple(second for _, second in pairs) for first, pairs in prefixes.items()}
        assert seconds == {
            67: (1531, 1597, 1621, 1627, 1657, 1681, 1723, 1753, 1801, 1873, 1933, 2017, 2083,
                 2137, 2251, 2293, 2593, 2707, 2797, 2803),
            73: (541, 547, 577, 613, 631, 661, 673, 691, 733, 757, 787, 823, 841, 877, 967, 997,
                 1033, 1051, 1093, 1153, 1201, 1213, 1237, 1297, 1321, 1381, 1453, 1621, 1657, 1681),
            121: (157, 193, 241, 277),
        }
        for first, values in seconds.items():
            print(f"{first}: {len(values)} second components remain in {list(values)}.")
    elif argv[1:] in (["--third-after-121"], ["--segmented-after-121"]):
        triples = verify_prefixes([121], residual, primes_below, factor_counts, 1_500_000, prefix_length=3)
        pairs = tuple((second, third) for _, second, third in triples[121])
        assert pairs == (
            (157, 1093), (157, 1153), (157, 1201), (157, 1213), (157, 1237), (157, 1297),
            (157, 1321), (157, 1381), (157, 1453), (157, 1621), (157, 1657), (157, 1681),
            (157, 1753), (157, 1873), (193, 541), (193, 673), (241, 361), (241, 397),
            (241, 421), (241, 457), (241, 577), (241, 613), (241, 661), (277, 313), (277, 361),
        )
        print(f"121: {len(pairs)} second and third component pairs remain in {list(pairs)}.")
        if argv[1:] == ["--segmented-after-121"]:
            pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
            residual["check_extra_bases_after_121"](pure["could_be_prime"], factor_counts)
            assert all(prefix[1:] in pairs for prefix in SEGMENTED_EXCLUSIONS_AFTER_121)
            assert not verify_prefixes(SEGMENTED_EXCLUSIONS_AFTER_121, residual, primes_below, factor_counts, 1_500_000,
                                       segment_limit=SEGMENT_LIMIT, factor_limit=SEGMENT_FACTOR_LIMIT,
                                       require_strong=True, minimum_repeated=6)
            excluded = {prefix[1:] for prefix in SEGMENTED_EXCLUSIONS_AFTER_121}
            assert all(prefix[1:] in pairs and prefix[1:] not in excluded
                       for prefix in LARGE_SEGMENT_EXCLUSIONS_AFTER_121)
            residual["check_seventh_base_after_121_157"](pure["could_be_prime"], factor_counts)
            assert not verify_prefixes(LARGE_SEGMENT_EXCLUSIONS_AFTER_121, residual, primes_below, factor_counts,
                                       1_500_000, segment_limit=200_000_000, factor_limit=500_000_000_000,
                                       require_strong=True, minimum_repeated=7)
            excluded.update(prefix[1:] for prefix in LARGE_SEGMENT_EXCLUSIONS_AFTER_121)
            print(f"121: {len(pairs) - len(excluded)} second and third component pairs remain "
                  f"in {[pair for pair in pairs if pair not in excluded]}.")


if __name__ == "__main__":
    main()
