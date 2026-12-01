"""Certify eight repeated bases after (121, 157, 1201, 11617).

The prerequisite --fourth-after-121-157 replay in
erdos1052-residual-4033-prefix.py checks the seven-base bound and frontier.
"""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import cache
from math import lcm, prod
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
    forest_interval = residual['forest_interval']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    fixed_bases = (11, 37, 61, 79, 109, 601)
    prefix = (157, 1201, 11617)
    fourth = prefix[-1]
    target = residual['TARGET'] / abundance(121)
    relative_target = target / prod(abundance(p) for p in prefix)

    def forbidden(value):
        return any((value + 1) % p == 0 for p in reserved)

    def search(extras, minima, loss, removed, fixed_power=None):
        upper = target if fixed_power is None else target / abundance(fixed_power)
        return forest_interval((*fixed_bases, *extras), upper / (repeated_abundance(minima) * loss), upper,
                               5 - removed, set(), lambda p: p > fourth and not forbidden(p)
                               and pure['could_be_prime'](p), simple_prefix=prefix)

    def forced_factors(base, valuation, *factors):
        for p in factors:
            assert factor_counts(p) == {p: 1}
            assert pow(base, 1 << valuation, p) == p - 1

    # The prefix forces six repeated bases and saturates 157 via 11617.
    # With exactly seven repeated bases there is one variable extra base.
    assert 121 == 11**2 and 122 == 2 * 61
    for p, factors in ((157, {2: 1, 79: 1}), (1201, {2: 1, 601: 1}), (11617, {2: 1, 37: 1, 157: 1})):
        assert factor_counts(p) == {p: 1} and factor_counts(p + 1) == factors
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert all(p % 109 not in (1, 108) for p in prefix)
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 37 + 1 == 2 * 19
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    forced_factors(109, 2, 1721441)
    assert forbidden(1721441)

    # 61^2 is below the fourth component, e61=3 would supply 7, and
    # e61=4 requires one of 6922921, 93553 or 29 to be the extra base.
    assert 61**2 < fourth and forbidden(61**3)
    assert factor_counts(61**4 + 1) == {2: 1, 6922921: 1}
    assert factor_counts(93553) == {93553: 1} and (6922921 + 1) % 93553 == 0
    assert factor_counts(29) == {29: 1} and (93553 + 1) % 29 == 0
    low_61 = (29, 93553, 6922921)

    # At 79, valuations 0, 2 and 3 are excluded, and 1 or 4 need the
    # specified extra base. At 601, every valuation below 5 is excluded.
    assert forbidden(79) and forbidden(601)
    forced_factors(79, 1, 3121)
    assert forbidden(3121) and 79**2 < fourth
    forced_factors(79, 2, 41, 433)
    forced_factors(79, 3, 17, 97)
    forced_factors(79, 4, 1021793)
    assert all(forbidden(p) for p in (41, 433, 17, 97, 1021793))
    forced_factors(601, 1, 313, 577)
    assert all(p < fourth and p not in (*fixed_bases, *prefix) for p in (313, 577))
    forced_factors(601, 2, 41, 1591050761)
    forced_factors(601, 3, 17, 433)
    forced_factors(601, 4, 97, 15809)
    assert all(forbidden(p) for p in (41, 1591050761, 17, 433, 97, 15809))

    # Bound the extra repeated base by deleting it, all its simple
    # suppliers, and their simple ancestors. No prefix simple supplies it.
    outer_bound = 10_000_000
    large_minima = {37: 16, 61: 5, 79: 32, 109: 32, 601: 32}
    checked = 0
    for removed in range(3):
        loss = abundance(outer_bound**2) * abundance(2 * outer_bound - 1)**removed
        scanned, possible = search((), large_minima, loss, removed)
        checked += scanned
        assert not possible, removed
    print(f'Checked {checked} large-base forest states.')

    # At most the extra base, and 79 when the extra base is 3121, can
    # return 109. Primitive primes for these sources cannot be repeated:
    # their residues are 1 mod218, unlike the other bases in either case.
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for p in (37, 61, 601):
        step = 32 if p == 601 else 1
        assert not any(pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus))
                       for e in range(0, lcm(period, step), step))
    assert all(e % 4 == 2 for e in range(period) if pow(79, e, 109) == 108)
    assert all(p % 218 != 1 for p in (*fixed_bases, 3121))
    assert 122 % 109

    # Primitive-factor budget (see erdos1052-compressed-suppliers.md):
    # LTE bounds the combined baseline return by 8. Any above-baseline
    # return of j copies forces j distinct simple vertices unable to
    # return 109. With two repeated suppliers the union has at least
    # max(j1,j2) vertices, and their combined above-baseline return is at
    # most 2*max(j1,j2). Thus a simple supplier must return at least
    # ceil((e109 - 1 - 8)/2). There are at most two available simple slots.
    primes = tuple(primes_below(outer_bound))
    least_root = {r: next((e for e in range(1, 55) if pow(r, e, 109) == 108), None) for r in range(109)}
    for p in primes:
        exponent = least_root[p % 109]
        assert exponent is None or pow(p, exponent, 109**5) != 109**5 - 1

    # Above this cutoff, after deleting the large 109 supplier and its
    # ancestors, at most one simple p remains. Its abundance forces
    # p+1 < 2*cutoff, so the extra base cannot divide its successor.
    cutoff = 220_000
    horizon = 2 * 109**8 - 1
    lower = relative_target / (repeated_abundance(large_minima) * abundance(cutoff**2) * abundance(horizon))
    assert lower > 1 and 1 / (lower - 1) < 2 * cutoff - 1
    for removed in (1, 2):
        loss = abundance(cutoff**2) * abundance(horizon)**removed
        _, possible = search((), large_minima, loss, removed)
        assert not possible, removed

    threshold = 1 / (relative_target - 1)
    first = (threshold.numerator + threshold.denominator - 1) // threshold.denominator
    candidates = {}
    for extra in (*primes[:bisect_left(primes, cutoff)], 1021793, 6922921):
        if extra in (2, *reserved, *fixed_bases, *prefix):
            continue
        minima = {37: 5 if extra == 19 else 8 if extra == 17 else 16,
                  61: 4 if extra in low_61 else 5,
                  79: 6 if extra == 3121 else 16 if extra == 1021793 else 32,
                  109: 16 if extra == 1601 else 32, 601: 32, extra: 2}
        for p, e in minima.items():
            while p**e <= fourth or forbidden(pow(p, e, modulus)) or pow(p, e, 157) == 156:
                e += 1
            minima[p] = e
        horizon = 2 * 109**((minima[109] - 8) // 2) - 1
        for removed in (1, 2):
            loss = abundance(horizon)**removed
            lower = relative_target / (repeated_abundance(minima) * loss)
            if lower <= 1:
                candidates[extra, removed] = (minima, horizon)
                continue
            if removed == 2:
                continue
            limit = 1 / (lower - 1)
            last = limit.numerator // limit.denominator
            if last < first:
                continue
            if last >= primes[-1] or last - first > 10_000:
                _, possible = search((extra,), minima, loss, removed)
                if possible:
                    candidates[extra, removed] = (minima, horizon)
                continue
            # The only retained additional simple costs one. Enumerate
            # its abundance interval, permitting every known odd factor
            # except 157, whose supply is already saturated.
            for p in primes[bisect_left(primes, first):bisect_right(primes, last)]:
                if p % 4 != 1 or p in (*fixed_bases, extra) or forbidden(p) or (p + 1) % 157 == 0:
                    continue
                quotient = (p + 1) // 2
                for factor in (*fixed_bases, extra, 1201, 11617):
                    while quotient % factor == 0:
                        quotient //= factor
                if quotient == 1:
                    candidates[extra, removed] = (minima, horizon)
                    break
    print(f'Checked bounded supports, leaving {len(candidates)} deletion intervals.')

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

    def impossible_power(base, exponent, repeated_bases):
        forced = set()
        stack = list(certified_odd_factors(base**exponent + 1).items())
        while stack:
            p, multiplicity = stack.pop()
            if p == 157 or p in reserved:
                return True
            if p in repeated_bases:
                continue
            if multiplicity > 1 or (p <= fourth and p not in prefix):
                return True
            if p in forced or p in prefix:
                continue
            forced.add(p)
            if sum(residual['twos'](p + 1) for p in forced) + 3 > 5:
                return True
            stack.extend(certified_odd_factors(p + 1).items())
        return False

    checked = 0
    final = set()
    for (extra, removed), (minima, horizon) in candidates.items():
        minima = minima.copy()
        for p, e in minima.items():
            while e < 14 and (forbidden(pow(p, e, modulus))
                              or impossible_power(p, e, (*fixed_bases, extra))):
                e += 1
            minima[p] = e
        loss = abundance(horizon)**removed
        scanned, possible = search((extra,), minima, loss, removed)
        checked += scanned
        if not possible:
            continue
        final.add((extra, removed))
        assert extra in (93553, 6922921) and minima[61] == 4
        # Fix e61=4 by taking its factor out of both interval endpoints.
        minima[61] = 5
        scanned, possible = search((extra,), minima, loss, removed)
        checked += scanned
        assert not possible, (extra, 'higher exponent')
        del minima[61]
        scanned, possible = search((extra,), minima, loss, removed, fixed_power=61**4)
        checked += scanned
        assert not possible, (extra, 'exponent four')
    assert final == {(93553, 1), (6922921, 1)}
    print(f'Checked {checked} successor-filtered forest states and final splits.')
    print('Prefix (121, 157, 1201, 11617) requires at least eight repeated bases.')


if __name__ == '__main__':
    main()
