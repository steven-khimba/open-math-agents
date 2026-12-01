"""Exclude the fixed prefix (73, 997, 1153, 39601) in the D=4033 residual."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def integer_root(value, exponent):
    if exponent == 1:
        return value
    low, high = 0, 1 << ((value.bit_length() + exponent - 1) // exponent)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**exponent <= value:
            low = middle
        else:
            high = middle
    return low


def verify():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    helper = run_path(str(directory / 'erdos1052-residual-4033-757-prefixes.py'))
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    possible_prime = pure['could_be_prime']
    smooth_parts = residual['smooth_parts']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    prefix = (73, 997, 1153)
    fourth = 39601
    fixed_base = 199
    bases = (37, 109, 199, 499, 577, 19801)
    known = {*bases, *prefix}
    target = residual['TARGET'] / abundance(fourth)
    relative_target = target / prod(abundance(p) for p in prefix)
    cutoff = (1 / (relative_target - 1)).__ceil__()
    cap = 200_000_000_000
    trial_primes = tuple(primes_below(isqrt(cap + 1) + 1))

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def allowed(w):
        return w % 4 == 1 and not forbidden(w)

    def factors(base, exponent, *primes):
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def forest(extras, floors, loss, simple_cost, unit_cost=False, needed_returns=0):
        lower = target / (prod(abundance(p**e) for p, e in floors.items()) * loss)
        return residual['forest_interval']((*bases, *extras), lower, target, simple_cost, set(),
                                          lambda p: p >= cutoff and not forbidden(p) and (not unit_cost or p % 4 == 1)
                                          and (p + 1) % 109**needed_returns == 0 and possible_prime(p),
                                          simple_prefix=prefix)

    def minimum_for(ratio):
        return (1 / (ratio - 1)).__ceil__()

    def maximum_for(ratio):
        return (1 / (ratio - 1)).__floor__()

    def powers(first, last, excluded, forced=None, maximum_base=None):
        if last < first:
            return
        limit = isqrt(last)
        if forced is not None:
            candidates = (forced,)
        elif limit <= trial_primes[-1]:
            candidates = trial_primes[:bisect_right(trial_primes, limit)]
        else:
            candidates = primes_below(limit + 1)
        for p in candidates:
            if p in excluded or p in reserved or p == 2 or (maximum_base is not None and p >= maximum_base):
                continue
            value = p*p
            while value < first:
                value *= p
            while value <= last:
                if allowed(value):
                    yield p, value
                value *= p

    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    incoming = Counter({37: 1, 109: 1})
    for p, successor in ((73, {2: 1, 37: 1}), (997, {2: 1, 499: 1}), (1153, {2: 1, 577: 1})):
        assert factor_counts(p) == {p: 1} and factor_counts(p + 1) == successor
        incoming.update({q: e for q, e in successor.items() if q != 2})
    assert fourth == fixed_base**2 and factor_counts(fourth + 1) == {2: 1, 19801: 1}
    incoming[19801] += 1
    assert 1153 < 19801 < fourth and set(incoming) == set(bases) - {fixed_base}
    assert residual['COST'] == 12 and cutoff == 28512099
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    assert factor_counts(37 + 1) == {2: 1, 19: 1}
    assert factor_counts(37**8 + 1) == {2: 1, 17: 1, 103308219233: 1}
    factors(37, 5, 1824841)
    assert 1824841 < cutoff and forbidden(37**6)
    assert forbidden(499) and forbidden(499**2) and forbidden(577**2)
    factors(499, 4, 401, 10457, 7393)
    factors(499, 8, 17, 593)
    factors(577, 1, 17)
    factors(577, 4, 41, 1351728281)
    factors(19801, 1, 9901)
    factors(19801, 2, 17, 229)
    factors(19801, 4, 182713, 420677273977)
    assert all(forbidden(p) for p in (401, 10457, 17, 593, 41, 1351728281, 182713, 420677273977, 103308219233))
    assert max(401, 10457, 7393, 17, 593, 229, 9901) < cutoff
    assert forbidden(19)
    factors(19, 2, 181)
    factors(19, 4, 17)
    assert max(17, 181) < cutoff

    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def can_return_109(p):
        return any(pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus)) for e in range(period))

    assert all((p + 1) % 109 for p in (*prefix, fourth))
    assert not any(can_return_109(p) for p in (37, 499, 577, 19801, 41, 1721441, 17, 97, 1601))
    assert all(p % 109 != 1 for p in known | {1601})
    generic = {37: 16, 109: 32, 499: 16, 577: 8, 19801: 8}

    # Exactly six repeats fixes all repeated bases. At least 31 copies
    # of 109 have to come from at most three further simple primes.
    checked = 0
    for removed in range(1, 4):
        scanned, possible = forest((), generic, abundance(2 * 109**11 - 1)**removed, 6 - removed)
        checked += scanned
        assert not possible, removed
    print(f'{fourth}: six repeats excluded ({checked} forest states).', flush=True)

    # With exactly seven repeats, first bound the unknown repeated base
    # by deleting its component, simple suppliers and simple ancestors.
    base_cutoff = 200_000_000
    assert helper['upper_baseline'](base_cutoff) <= 5
    for removed in range(3):
        loss = abundance(base_cutoff**2) * abundance(2 * base_cutoff - 1)**removed
        assert not forest((), generic, loss, 5 - removed)[1], removed

    # One repeated returner has baseline <=5. Each lift occupies a simple
    # slot with a prime that cannot return109. At exponent 16 the sole
    # extra base must be1601 and cannot return. Hence the simple supplier
    # at horizon exists, and parity leaves exactly two later simple atoms.
    horizon = 2 * 109**8 - 1
    assert 32 - 1 - 5 - 2 >= 16 and 16 - 1 >= 15
    exceptional_small = {17, 19, 1601, 9901}
    for p in exceptional_small:
        floors = {37: 7 if p == 19 else 8 if p == 17 else 16, 109: 16 if p == 1601 else 32,
                  499: 16, 577: 3 if p == 17 else 8, 19801: 3 if p == 9901 else 8, p: 8 if p == 19 else 2}
        for q, exponent in floors.items():
            while q**exponent < cutoff or not allowed(q**exponent):
                exponent += 1
            floors[q] = exponent
        for removed in (1, 2):
            assert not forest((p,), floors, abundance(horizon)**removed, 5 - removed, unit_cost=True)[1], (p, removed)
    generic_cap = prod(abundance(p**e) for p, e in generic.items())
    ratio = relative_target / (generic_cap * abundance(horizon)**2)
    assert ratio > 1
    last = maximum_for(ratio)
    assert last < horizon
    for q, value in powers(cutoff, last, known | exceptional_small, maximum_base=base_cutoff):
        assert factor_counts(value + 1).keys() - known - {2}, (q, value)

    def exclude_pair(upper_cap, excluded, boundary, maximum_base=None):
        # One repeated power and one simple remain. The smaller is
        # bounded by its two possible abundance contributions. If it
        # is repeated, its successor cannot name the larger simple.
        ratio = relative_target / upper_cap
        assert ratio > 1
        first_maximum = (2 * ratio / (ratio - 1)).__floor__()
        assert first_maximum < boundary
        known_primes = tuple(primes_below(isqrt(first_maximum) + 1))
        for q, value in powers(cutoff, first_maximum, known | excluded, maximum_base=maximum_base):
            assert factor_counts(value + 1).keys() - known - {2}, (q, value)

        checked = 0

        def simple_first(simple, repeated_base=None):
            nonlocal checked
            checked += 1
            remaining = relative_target / abundance(simple)
            if remaining <= 1:
                return
            second_ratio = remaining / upper_cap
            assert second_ratio > 1, (simple, repeated_base)
            first = max(simple + 1, minimum_for(remaining))
            last = maximum_for(second_ratio)
            for q, value in powers(first, last, known | excluded | {simple}, repeated_base, maximum_base):
                assert value < boundary and factor_counts(value + 1).keys() - known - {2, simple}, (simple, q, value)

        cores = smooth_parts((first_maximum + 1) // 2, tuple(sorted(known)))
        for core in cores:
            simple = 2 * core - 1
            if simple >= cutoff and allowed(simple) and possible_prime(simple):
                simple_first(simple)
            exponent = 1
            while 2 * core * 11**exponent - 1 <= first_maximum:
                first_base = max(11, integer_root(cutoff // (2 * core), exponent) + 1)
                last_base = integer_root((first_maximum + 1) // (2 * core), exponent)
                low, high = first_base, last_base
                while low <= high:
                    middle = (low + high) // 2
                    if abundance(2 * core * middle**exponent - 1) * abundance(middle**2) >= ratio:
                        low = middle + 1
                    else:
                        high = middle - 1
                for q in range(first_base, high + 1):
                    if q in (*reserved, *known, *excluded) or q % 2 == 0 or not possible_prime(q):
                        continue
                    if maximum_base is not None and q >= maximum_base:
                        continue
                    simple = 2 * core * q**exponent - 1
                    if (allowed(simple) and possible_prime(simple)
                        and all(q % p for p in known_primes[:bisect_right(known_primes, isqrt(q))])):
                        simple_first(simple, q)
                exponent += 1
        return checked

    checked = exclude_pair(generic_cap * abundance(horizon), exceptional_small, horizon, base_cutoff)
    print(f'{fourth}: seven repeats excluded ({checked} first-simple bands).', flush=True)

    # Shared search for tails with no small simple. Low powers of known
    # repeats either use their known support or expose new optional bases.
    @cache
    def successor_factors(value):
        assert value <= cap
        return factor_counts(value + 1)

    def unsupported(value, support):
        factors_at_value = successor_factors(value)
        if any(factors_at_value.get(p, 0) + incoming[p] > 1 for p in prefix):
            return None
        if factors_at_value.get(fixed_base, 0) + incoming[fixed_base] > 2:
            return None
        return factors_at_value.keys() - support - {2}

    def support_minima(extras, optional_count, maximum_base=None, direct_simple=False):
        support = known | set(extras)
        minima, next_supports = {}, set()
        for p in (*(set(bases) - {fixed_base}), *extras):
            exponent = max(2, incoming[p], 3 if p == 37 else 4 if p == 109 else 2)
            value = p**exponent
            while True:
                if value >= cutoff and allowed(value):
                    if value > cap:
                        break
                    destinations = unsupported(value, support)
                    if destinations is not None:
                        if not destinations:
                            break
                        if direct_simple and len(destinations) == 1 and all(
                                q >= cutoff and allowed(q) and successor_factors(value)[q] == 1 for q in destinations):
                            break
                        if (len(destinations) <= optional_count - len(extras) and not destinations.intersection(reserved)
                            and all(maximum_base is None or q < maximum_base for q in destinations)):
                            next_supports.add(tuple(sorted(destinations)))
                value *= p
            minima[p] = value
        return minima, next_supports

    def exclude_repeated_tail(count, loss, maximum_base=None, exception=()):
        queue, visited = [()], set()
        checked = [0] * count
        while queue:
            extras = tuple(sorted(queue.pop()))
            if extras in visited or (exception and extras == exception):
                continue
            visited.add(extras)
            minima, forced_supports = support_minima(extras, count, maximum_base)
            queue.extend((*extras, *extra) for extra in forced_supports)
            support = known | set(extras)
            ratio = relative_target / (loss * prod(abundance(p) for p in minima.values()))
            assert ratio > 1, extras

            def recurse(first, ratio, slots, chosen, pending):
                if slots == 0:
                    return
                assert ratio > 1, (extras, tuple(chosen))
                last = (slots * ratio / (ratio - 1)).__floor__() if slots > 1 else maximum_for(ratio)
                assert last <= cap, (extras, tuple(chosen), last)
                forced = pending if len(pending) == slots else (None,)
                for required in forced:
                    for p, value in powers(first, last, support | chosen, required, maximum_base):
                        checked[count - slots] += 1
                        unknown = unsupported(value, support | chosen | {p})
                        if unknown is None:
                            continue
                        remaining = (pending - {p}) | unknown
                        if len(remaining) > slots - 1 or remaining.intersection(reserved):
                            continue
                        assert slots > 1, (extras, chosen, p, value)
                        recurse(value + 1, ratio / abundance(value), slots - 1, chosen | {p}, remaining)

            recurse(cutoff, ratio, count - len(extras), set(), set())
        return len(visited), checked

    # Eight repeats leave one later simple. If both extra repeated bases
    # are bounded, the 109 budget makes this simple large except for the
    # valuation-two support pair, which is tested directly.
    base_cutoff = 1_000_000_000
    assert helper['upper_baseline'](base_cutoff) <= 5
    assert 32 - 1 - 2 * (5 + 1) >= 7 and 16 - 1 - (5 + 1) >= 7 and 8 - 1 == 7
    horizon = 2 * 109**7 - 1
    outlying = (41, 1721441)
    minimums, _ = support_minima(outlying, 2, base_cutoff, direct_simple=True)
    lower = target / prod(abundance(value) for value in minimums.values())
    assert not residual['forest_interval']((*bases, *outlying), lower, target, 4, set(),
                                           lambda p: p >= cutoff and allowed(p) and possible_prime(p)
                                           and (p + 1) % 109**3 == 0, simple_prefix=prefix)[1]
    visited, checked = exclude_repeated_tail(2, abundance(horizon), base_cutoff, outlying)
    print(f'{fourth}: bounded exact-eight support excluded ({visited} modes, {checked} power counts).', flush=True)

    # With a large extra base, the low phases at 37, 577, and 19801
    # either require an explicit pair of new repeated bases or fail.
    for pair, floors in (((17, 103308219233), {**generic, 37: 8, 577: 3}),
                         ((41, 1351728281), {**generic, 577: 4}),
                         ((182713, 420677273977), {**generic, 19801: 4})):
        for q in pair:
            floors[q] = 2
        for q, exponent in floors.items():
            while q**exponent < cutoff or not allowed(q**exponent):
                exponent += 1
            floors[q] = exponent
        assert not forest(pair, floors, Fraction(1), 4, unit_cost=True)[1], pair
    for q in exceptional_small:
        floors = {37: 7 if q == 19 else 16, 109: 16 if q == 1601 else 32, 499: 16,
                  577: 3 if q == 17 else 8, 19801: 3 if q == 9901 else 8, q: 8 if q == 19 else 2}
        for p, exponent in floors.items():
            while p**exponent < cutoff or not allowed(p**exponent):
                exponent += 1
            floors[p] = exponent
        for removed in (0, 1):
            loss = abundance(base_cutoff**2) * abundance(2 * base_cutoff - 1)**removed
            assert not forest((q,), floors, loss, 4 - removed, unit_cost=True)[1], (q, removed)

    # Delete one large extra power and, if its base is supplied by the
    # sole simple, delete that simple as well. If the simple is retained
    # its successor cannot name the large base, giving a two-atom pair.
    large_cap = generic_cap * abundance(base_cutoff**2)
    ratio = relative_target / (large_cap * abundance(2 * base_cutoff - 1))
    assert ratio > 1
    last = maximum_for(ratio)
    assert last < base_cutoff
    for q, value in powers(cutoff, last, known | exceptional_small):
        assert factor_counts(value + 1).keys() - known - {2}, (q, value)
    checked = exclude_pair(large_cap, exceptional_small, base_cutoff)
    print(f'{fourth}: large-base exact-eight support excluded ({checked} first-simple bands).', flush=True)

    # Nine repeats is the maximum and leaves no simple after the prefix.
    visited, checked = exclude_repeated_tail(3, Fraction(1))
    print(f'{fourth}: nine repeats excluded ({visited} support modes, {checked} power counts).', flush=True)


if __name__ == '__main__':
    verify()
