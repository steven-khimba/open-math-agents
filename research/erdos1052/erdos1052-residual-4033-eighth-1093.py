"""Certify eight repeated bases after (121, 157, 1093).

Prerequisite: erdos1052-residual-4033-prefix.py --fourth-after-121-157-1093
bounds the fourth component to [162601, 325453] and proves at least seven repeats.
"""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import cache
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def repeated_abundance(minima):
    return prod(abundance(p**e) for p, e in minima.items())


def main():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    primes_below = gaps['primes_below']
    forest = residual['forest_interval']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    bases = (11, 37, 61, 79, 109, 547)
    first_simples = (157, 1093)
    target = residual['TARGET'] / abundance(121)
    first_fourth, last_fourth = 162601, 325453
    primes = tuple(primes_below(7_000_001))

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def factors(base, exponent, *primes):
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def chain(*primes):
        for p, q in zip(primes, primes[1:]):
            assert factor_counts(q) == {q: 1} and (p + 1) % q == 0

    # The prefix forces six repeated bases. At the numerical fourth frontier
    # all subsequently chosen powers are above first_fourth.
    assert 121 == 11**2 and 122 == 2 * 61
    assert factor_counts(157) == {157: 1} and factor_counts(158) == {2: 1, 79: 1}
    assert factor_counts(1093) == {1093: 1} and factor_counts(1094) == {2: 1, 547: 1}
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert 61**2 < first_fourth and 79**2 < first_fourth
    assert all(p % 109 not in (1, 108) for p in first_simples)
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 37 + 1 == 2 * 19
    factors(109, 4, 1721441)
    assert forbidden(1721441)
    assert forbidden(79) and forbidden(547**2)
    factors(79, 2, 3121)
    factors(79, 4, 41, 433)
    factors(79, 8, 17, 97)
    factors(79, 16, 1021793)
    assert all(forbidden(p) for p in (3121, 41, 433, 17, 97, 1021793))
    factors(547, 1, 137)
    factors(547, 4, 41, 113)
    factors(547, 8, 17)
    assert 121 < 137 < 157 and 113 < 121 and forbidden(41) and forbidden(17)
    factors(61, 4, 6922921)
    chain(6922921, 93553, 29)
    factors(61, 5, 31, 1238411)
    factors(61, 6, 1861, 13842121)
    factors(61, 7, 31)
    factors(61, 8, 17, 12401)
    factors(61, 10, 41, 1861)
    assert all(forbidden(p) for p in (1238411, 1861, 13842121, 17, 12401))
    assert all(forbidden(61**e) for e in (3, 9))
    low_61 = (29, 93553, 6922921)

    # Only the unknown repeated base or 79 can return 109. The latter
    # needs 3121 as the unknown repeated base, whose 109 phase forces
    # absent 101. So there is at most one repeated supplier.
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for p in (37, 61, 547):
        assert not any(pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus))
                       for e in range(period))
    for p in (79, 3121):
        assert all(e % 4 == 2 for e in range(period) if pow(p, e, 109) == 108)
    factors(3121, 2, 101)
    assert 101 < 121
    assert all(p % 218 != 1 for p in (*bases, 3121)) and 122 % 109

    # Separate complete Hensel lifts for fourths with undetermined support.
    # The only base <10^8 with a 109-adic baseline >=6 is 1.
    outer_bound = 100_000_000
    roots, root_modulus = list(range(1, 109)), 109
    for _ in range(5):
        larger = root_modulus * 109
        roots = [r + i * root_modulus for r in roots for i in range(109)
                 if pow(r + i * root_modulus, 108, larger) == 1]
        root_modulus = larger
    assert root_modulus > outer_bound and [r for r in roots if r < outer_bound] == [1]

    def search(fourth, extras, minima, loss, removed, fixed_power=None, unit_cost=True):
        upper = target if fixed_power is None else target / abundance(fixed_power)
        return forest((*bases, *extras), upper / (repeated_abundance(minima) * loss), upper,
                      5 - removed, set(), lambda p: p > fourth and not forbidden(p)
                      and (not unit_cost or p % 4 == 1) and pure['could_be_prime'](p),
                      simple_prefix=(*first_simples, fourth))

    def minima_for(fourth, extra, tight_61=False):
        minima = {37: 5 if extra == 19 else 8 if extra == 17 else 16,
                  61: 4 if extra in low_61 else (7 if extra == 31 else 11) if tight_61 else 5,
                  79: 6 if extra == 3121 else 16 if extra == 1021793 else 32,
                  109: 16 if extra == 1601 else 32,
                  547: 3 if extra == 137 else 8 if extra == 17 else 16, extra: 2}
        for p, e in minima.items():
            while (p**e <= fourth or forbidden(pow(p, e, modulus)) or pow(p, e, 4) != 1
                   or (fourth == 171757 and pow(p, e, 157) == 156)):
                e += 1
            minima[p] = e
        return minima

    def retained_simple_possible(fourth, extra, minima, horizon, removed):
        remaining = target / prod(abundance(p) for p in (*first_simples, fourth))
        if remaining <= 1:
            return False
        loss = abundance(horizon)**removed
        lower = remaining / (repeated_abundance(minima) * loss)
        if lower <= 1:
            return True
        if removed == 2:
            return False
        threshold = 1 / (remaining - 1)
        first = max(fourth + 1, (threshold.numerator + threshold.denominator - 1) // threshold.denominator)
        last = int(1 / (lower - 1))
        if last < first:
            return False
        if last >= primes[-1] or last - first > 10_000:
            return search(fourth, (extra,), minima, loss, removed)[1]
        for p in primes[bisect_left(primes, first):bisect_right(primes, last)]:
            if p % 4 != 1 or p in (*bases, extra) or forbidden(p):
                continue
            if fourth == 171757 and (p + 1) % 157 == 0:
                continue
            quotient = (p + 1) // 2
            for factor in (*bases, extra, *first_simples, fourth):
                while quotient % factor == 0:
                    quotient //= factor
            if quotient == 1:
                return True
        return False

    # Split the whole fourth interval, including repeated fourth powers.
    # Extra bases of the fourth successor cannot be previously unseen
    # simple vertices, since each factor is below the fourth component.
    # Only a single extra repeated base is available under the assumption.
    fourth_atoms = [(p, p) for p in primes[bisect_left(primes, first_fourth):bisect_right(primes, last_fourth)]
                    if not forbidden(p)]
    for p in primes[:bisect_right(primes, isqrt(last_fourth))]:
        if p in (2, *reserved, *first_simples):
            continue
        power = p*p
        while power < first_fourth:
            power *= p
        while power <= last_fourth:
            if not forbidden(power):
                fourth_atoms.append((power, p))
            power *= p
    fixed_supports = []
    undetermined_supports = set()
    for fourth, p in sorted(fourth_atoms):
        successor = factor_counts(fourth + 1)
        unknown = set(successor) - {2, *bases, *first_simples}
        if p != fourth and p not in bases:
            unknown.add(p)
        if len(unknown) > 1:
            continue
        assert p == fourth, (fourth, p, unknown)
        if not unknown:
            undetermined_supports.add(fourth)
            continue
        extra, = unknown
        fixed_supports.append((fourth, extra, successor.get(109, 0)))
    assert undetermined_supports == {167017, 171757, 240943, 306463, 324763}
    # The high-cost fourths exceed the budget or oversupply 11^2.
    assert all(residual['twos'](w + 1) >= 4 for w in (240943, 306463))
    assert (324763 + 1) % 11**3 == 0

    # In a fixed support, direct repeated returns have baseline <=3. If
    # the fixed fourth is 1 mod109 it can absorb one primitive prime.
    # Each other lift consumes one future simple slot, with that simple
    # unable to supply 109. At least one future simple is necessary,
    # since a simple fourth supplies at most two and e109>=16. Parity
    # then forces two future simples and all twelve components cost one.
    least_root = {r: next((e for e in range(1, 55) if pow(r, e, 109) == 108), None) for r in range(109)}
    for p in primes[:bisect_right(primes, last_fourth)]:
        e = least_root[p % 109]
        assert e is None or pow(p, e, 109**4) != 109**4 - 1
    assert 2 * 109**3 - 1 > last_fourth
    candidates = {}
    for fourth, extra, supply_at_fourth in fixed_supports:
        if fourth % 4 != 1:
            continue
        minima = minima_for(fourth, extra)
        baseline = 3 + (fourth % 109 == 1)
        remaining = minima[109] - 1 - supply_at_fourth
        horizon = 2 * 109**((remaining - baseline + 1) // 2) - 1
        for removed in (1, 2):
            if retained_simple_possible(fourth, extra, minima, horizon, removed):
                candidates[fourth, extra, removed] = (minima, horizon)
    assert len(candidates) == 48
    print(f'Fixed-support fourths leave {len(candidates)} deletion intervals.')

    # Bound the undetermined extra base without assuming any future simple.
    large = {37: 16, 61: 11, 79: 32, 109: 32, 547: 16}
    cutoff = 50_000
    for fourth in (167017, 171757):
        for removed in range(3):
            loss = abundance(outer_bound**2) * abundance(2 * outer_bound - 1)**removed
            assert not search(fourth, (), large, loss, removed, unit_cost=False)[1]
        # The baseline bound now gives at least one future simple, and
        # parity again forces two. For medium extras keep at most one
        # simple in a short explicit interval after large-supplier deletion.
        horizon = 2 * 109**9 - 1
        remaining = target / prod(abundance(p) for p in (*first_simples, fourth))
        lower = remaining / (repeated_abundance(large) * abundance(cutoff**2) * abundance(horizon))
        assert lower > 1
        first = int(1 / (remaining - 1)) + 1
        last = int(1 / (lower - 1))
        assert last < primes[-1]
        medium = {93553, 6922921, 1021793}
        for p in primes[bisect_left(primes, first):bisect_right(primes, last)]:
            if p % 4 != 1 or forbidden(p) or (fourth == 171757 and (p + 1) % 157 == 0):
                continue
            unknown = set(factor_counts(p + 1)) - {2, *bases, *first_simples, fourth}
            assert unknown, (fourth, p)
            if len(unknown) == 1 and min(unknown) >= cutoff:
                medium.update(unknown)
        for extra in (*primes[:bisect_left(primes, cutoff)], *sorted(medium)):
            if extra in (2, *reserved, *bases, *first_simples, fourth):
                continue
            minima = minima_for(fourth, extra, tight_61=True)
            baseline = 5 + (fourth % 109 == 1)
            horizon = 2 * 109**((minima[109] - baseline) // 2) - 1
            for removed in (1, 2):
                if retained_simple_possible(fourth, extra, minima, horizon, removed):
                    candidates[fourth, extra, removed] = (minima, horizon)
    print(f'All fourths leave {len(candidates)} deletion intervals.')

    trial_primes = primes[:bisect_left(primes, 500_001)]

    @cache
    def certified_odd_factors(value):
        value >>= residual['twos'](value)
        counts = {}
        for p in trial_primes:
            if p*p > value:
                if value > 1:
                    counts[value] = 1
                break
            if value % p == 0:
                exponent = 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                counts[p] = exponent
        return counts

    def impossible_power(base, exponent, fourth, repeated_bases):
        prefix = {*first_simples, fourth}
        forced = set()
        stack = list(certified_odd_factors(base**exponent + 1).items())
        while stack:
            p, multiplicity = stack.pop()
            if p in reserved or (fourth == 171757 and p == 157):
                return True
            if p in repeated_bases:
                continue
            if multiplicity > 1 or p % 4 != 1 or (p <= fourth and p not in prefix):
                return True
            if p in forced or p in prefix:
                continue
            forced.add(p)
            if len(forced) > 2:
                return True
            stack.extend(certified_odd_factors(p + 1).items())
        return False

    checked = 0
    final = set()
    for (fourth, extra, removed), (minima, horizon) in candidates.items():
        minima = minima.copy()
        for p, e in minima.items():
            while e < 16 and (p**e <= fourth or forbidden(pow(p, e, modulus)) or pow(p, e, 4) != 1
                              or impossible_power(p, e, fourth, (*bases, extra))):
                e += 1
            minima[p] = e
        loss = abundance(horizon)**removed
        scanned, possible = search(fourth, (extra,), minima, loss, removed)
        checked += scanned
        if not possible:
            continue
        final.add((fourth, extra, removed))
        assert fourth in (167017, 171757) and extra in (93553, 6922921) and minima[61] == 4
        minima[61] = 5
        scanned, possible = search(fourth, (extra,), minima, loss, removed)
        checked += scanned
        assert not possible, (fourth, extra, 'higher exponent')
        del minima[61]
        scanned, possible = search(fourth, (extra,), minima, loss, removed, fixed_power=61**4)
        checked += scanned
        assert not possible, (fourth, extra, 'exponent four')
    assert final == {(w, p, 1) for w in (167017, 171757) for p in (93553, 6922921)}
    print(f'Checked {checked} successor-filtered forest states and final splits.')
    print('Prefix (121, 157, 1093) requires at least eight repeated bases.')


if __name__ == '__main__':
    main()
