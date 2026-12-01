"""Certify eight repeated bases after (121, 241, 397).

Run erdos1052-residual-4033-prefix.py --fourth-after-121-241 for the
fourth-component frontier used below.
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


def check_fourth_1681():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    factor_counts = binary['factor_counts']
    reserved = (3, 5, 7, 11, 13)
    modulus = prod(reserved)
    bases = (29, 37, 41, 61, 109, 199)
    target = residual['TARGET'] / (abundance(121) * abundance(1681))

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def forced_factor(base, valuation, p):
        assert factor_counts(p) == {p: 1}
        assert pow(base, 1 << valuation, p) == p - 1

    # The prefix forces all seven repeated bases, including 11 already
    # saturated by 241. The fixed repeated components are 11^2 and 41^2.
    assert 121 == 11**2 and 122 == 2 * 61
    assert factor_counts(241) == {241: 1} and 242 == 2 * 11**2
    assert factor_counts(397) == {397: 1} and 398 == 2 * 199
    assert 1681 == 41**2 and 1682 == 2 * 29**2
    assert max(bases) < 241 and 2**18 + 1 == 5 * 13 * 37 * 109
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 37 + 1 == 2 * 19
    assert factor_counts(61**2 + 1) == {2: 1, 1861: 1}
    assert (1861 + 1) % 7 == (61**3 + 1) % 7 == 0
    forced_factor(109, 2, 1721441)
    assert forbidden(1721441)

    # A valuation below 3 at 29 forces 5, 421, or 353641 -> 151.
    assert (29 + 1) % 5 == 0
    forced_factor(29, 1, 421)
    forced_factor(29, 2, 353641)
    assert factor_counts(151) == {151: 1} and (353641 + 1) % 151 == 0
    assert all(p < 1681 and p not in (*bases, 11, 241, 397) for p in (421, 151))

    # A valuation below 4 at 199 forces a reserved return. At valuation
    # one the forced simple chain ends at 619, whose successor supplies 5.
    assert (199 + 1) % 5 == 0
    forced_factor(199, 1, 19801)
    for p, q in ((19801, 9901), (9901, 4951), (4951, 619)):
        assert factor_counts(q) == {q: 1} and (p + 1) % q == 0
        assert q not in (*bases, 11)
    forced_factor(199, 2, 784119601)
    forced_factor(199, 3, 17)
    assert all(forbidden(p) for p in (619, 784119601, 17))

    # At most three further simple primes must send 31 copies of 109.
    assert all(w % 109 for w in (122, 242, 398, 1682))
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for base, step in ((29, 8), (37, 1), (61, 1), (199, 16)):
        assert not any(pow(base, e, 109) == 108 and not forbidden(pow(base, e, modulus))
                       for e in range(0, lcm(period, step), step))
    horizon = 2 * 109**11 - 1
    minima = {29: 8, 37: 16, 61: 4, 109: 32, 199: 16}
    repeated_upper = prod(abundance(p**e) for p, e in minima.items())

    def allowed(p):
        return p > 1681 and not forbidden(p) and pure['could_be_prime'](p)

    checked = 0
    for removed in range(1, 4):
        lower = target / (repeated_upper * abundance(horizon)**removed)
        scanned, possible = residual['forest_interval'](bases, lower, target, 5 - removed, set(), allowed,
                                                       simple_prefix=(241, 397))
        checked += scanned
        assert possible == (removed == 1), removed

    # Any visible forest must contain both additional primes. Their cost
    # leaves room for just the one deleted prime in the original forest.
    visible = (241, 397, 79201, 167017)
    assert sum(residual['twos'](p + 1) for p in visible) == 4
    lower = target / (repeated_upper * abundance(horizon))
    for omitted in visible[2:]:
        scanned, possible = residual['forest_interval'](bases, lower, target, 4, set(),
                                                       lambda p: p != omitted and allowed(p), simple_prefix=(241, 397))
        checked += scanned
        assert not possible, omitted

    # Exponent 61>=5 has too little abundance. Exponent 61=4 forces
    # a new simple prime which is too small to be the deleted supplier.
    minima[61] = 5
    upper = abundance(horizon) * prod(abundance(p) for p in visible)
    upper *= prod(abundance(p**e) for p, e in minima.items())
    assert upper < target
    assert factor_counts(61**4 + 1) == {2: 1, 6922921: 1}
    assert max(visible) < 6922921 < horizon
    print(f'Prefix (121, 241, 397, 1681) requires eight repeated bases ({checked} forest states).')



def check_simple_fourths():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    primes_below = gaps['primes_below']
    forest_interval = residual['forest_interval']
    reserved = (3, 5, 7, 11, 13)
    modulus = prod(reserved)
    fixed_bases = (37, 61, 109, 199)
    target = residual['TARGET'] / abundance(121)
    known_extra = {1657: 829, 1753: 877, 2293: 31, 2557: 1279, 2917: 1459}

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def factors(base, exponent, *divisors):
        for p in divisors:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def chain(*primes):
        for p, q in zip(primes, primes[1:]):
            assert factor_counts(q) == {q: 1} and (p + 1) % q == 0

    def search(extras, fourth, minima, loss, removed, fixed_power=None):
        upper = target if fixed_power is None else target / abundance(fixed_power)
        return forest_interval((*fixed_bases, *extras), upper / (repeated_abundance(minima) * loss), upper,
                               5 - removed, set(), lambda p: p > fourth and not forbidden(p)
                               and pure['could_be_prime'](p), simple_prefix=(241, 397, fourth))

    # Each simple fourth forces a sixth repeated base q via its successor.
    # With exactly seven repeated bases there is one variable extra base s.
    for w, q in known_extra.items():
        assert factor_counts(w) == {w: 1} and factor_counts(q) == {q: 1}
        assert factor_counts(w + 1) == ({2: 1, 31: 1, 37: 1} if w == 2293 else {2: 1, q: 1})
        assert q < w and q not in (*fixed_bases, 241, 397)
    assert all(w % 109 not in (1, 108) for w in (241, 397, *known_extra))

    # Low phases at the mandatory bases give the minima used below.
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 37 + 1 == 2 * 19
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    factors(109, 4, 1721441)
    assert forbidden(1721441)
    assert (199 + 1) % 5 == 0
    factors(199, 2, 19801)
    chain(19801, 9901, 4951, 619, 5)
    factors(199, 4, 784119601)
    factors(199, 8, 17, 401)
    assert all(forbidden(p) for p in (784119601, 17, 401))
    low_199 = {619, 4951, 9901, 19801}
    assert not low_199.intersection(known_extra.values())
    factors(61, 2, 1861)
    factors(61, 4, 6922921)
    chain(6922921, 93553, 29)
    factors(61, 6, 13842121)
    factors(61, 7, 31)
    factors(61, 8, 17, 12401)
    assert all(forbidden(p) for p in (1861, 13842121, 17, 12401))
    assert all(forbidden(61**e) for e in (3, 5, 9))
    low_61 = {29, 93553, 6922921}

    # At 31, odd exponents cost five dyadic units, exceeding the total
    # budget once seven repeats and three fixed simples are counted.
    assert residual['twos'](31 + 1) == 5
    assert forbidden(31**2)
    factors(31, 4, 409, 1129)
    assert 397 < min(409, 1129) and max(409, 1129) < 2293
    assert forbidden(829)
    factors(829, 2, 17, 29, 41)
    assert all(forbidden(p) for p in (17, 29, 41))
    factors(829, 4, 236150096041)
    assert forbidden(236150096041)
    factors(877, 1, 439)
    factors(877, 3, 139, 439)
    assert all(forbidden(p) for p in (139, 439))
    assert forbidden(877**2) and forbidden(877**5)
    factors(877, 4, 7057, 41912953)
    chain(7057, 3529)
    chain(41912953, 229)
    # At v2(e877)=2 with s=229 the three forced further simples
    # 7057,3529,41912953 exceed the two available slots. If s is
    # neither 229 nor 41912953, simple 41912953 forces absent 229.
    assert 1753 < min(7057, 3529, 41912953) and 229 < 241
    assert forbidden(1279) and forbidden(1279**2)
    factors(1279, 4, 2393, 4481)
    assert all(forbidden(p) for p in (2393, 4481))
    assert forbidden(1459)
    factors(1459, 2, 1064341)
    chain(1064341, 19)
    factors(1459, 4, 337, 6722971513)
    assert all(forbidden(p) for p in (337, 6722971513))

    bounds = {1657: 500_000, 1753: 1_000_000, 2293: 10_000, 2557: 1_000_000, 2917: 50_000}
    exceptions = {1657: {236150096041}, 1753: {41912953}, 2293: set(), 2557: set(), 2917: {1064341}}
    large_checked = 0
    for fourth, q in known_extra.items():
        # Outside the finite exceptions, delete a large s, its simple
        # suppliers and their simple ancestors. Fixed prefix simples remain.
        for removed in range(3):
            bound = bounds[fourth]
            loss = abundance(bound**2) * abundance(2 * bound - 1)**removed
            scanned, possible = search((q,), fourth, {37: 16, 61: 5, 109: 32, 199: 16, q: 8}, loss, removed)
            large_checked += scanned
            assert not possible, (fourth, removed)
    print(f'Checked {large_checked} large-base forest states.')

    # Among the fixed repeated bases, only 199 and q=1459 can send 109,
    # both in exponent valuation one. The exceptional s sets they need
    # are disjoint and the members cannot themselves return 109. The one
    # modular exception 4951 needs an odd exponent, which forces absent 619.
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(q):
        return tuple(e for e in range(period)
                     if pow(q, e, 109) == 108 and not forbidden(pow(q, e, modulus)))

    assert all(not return_phases(q) for q in (37, 61, 829, 877, 31, 1279))
    assert all(e % 4 == 2 for q in (1459, 199) for e in return_phases(q))
    assert all(not return_phases(q) for q in (619, 9901, 19801, 19, 1064341))
    assert all(e % 2 for e in return_phases(4951))
    assert 4952 % 619 == 0 and 619 < min(known_extra)
    assert not low_199.intersection((19, 1064341))
    assert all(q % 218 != 1 for q in (*fixed_bases, *known_extra.values(), *low_199, 19, 1064341))

    # The primitive-factor budget in erdos1052-compressed-suppliers.md
    # now applies to the sole possible repeated supplier: its baseline
    # is <=4 and extra j copies cost j of the two remaining simple slots.
    # Those j primes cannot return 109. Thus a simple supplier returns
    # >= ceil((e109 - 1 - 4) / 2), and we delete it and its ancestors.
    primes = tuple(primes_below(1_000_001))
    least_root = {r: next((e for e in range(1, 55) if pow(r, e, 109) == 108), None) for r in range(109)}
    candidates = {}
    for fourth, q in known_extra.items():
        bound = bounds[fourth]
        special = {*low_61, *low_199, 784119601, *exceptions[fourth]}
        simple_prefix = (241, 397, fourth)
        relative_upper = target / prod(abundance(p) for p in simple_prefix)
        threshold = 1 / (relative_upper - 1)
        first = max(fourth + 1, (threshold.numerator + threshold.denominator - 1) // threshold.denominator)
        for s in (*primes[:bisect_left(primes, bound)], *sorted(p for p in special if p >= bound)):
            if s in (2, *simple_prefix, q, *reserved, *fixed_bases):
                continue
            for source in (s, 199, q):
                root = least_root[source % 109]
                assert root is None or pow(source, root, 109**5) != 109**5 - 1
            q_minimum = {829: 4 if s == 236150096041 else 8,
                         877: 4 if s == 41912953 else 7 if s == 439 else 8,
                         31: 8, 1279: 8, 1459: 2 if s in (19, 1064341) else 8}[q]
            minima = {37: 5 if s == 19 else 8 if s == 17 else 16,
                      61: 2 if s == 1861 else 4 if s in low_61 else 7 if 31 in (q, s) else 11,
                      109: 16 if s == 1601 else 32,
                      199: 2 if s in low_199 else 4 if s == 784119601 else 16,
                      q: q_minimum, s: 2}
            for p, e in minima.items():
                while p**e <= fourth or forbidden(pow(p, e, modulus)):
                    e += 1
                minima[p] = e
            horizon = 2 * 109**((minima[109] - 4) // 2) - 1
            for removed in (1, 2):
                loss = abundance(horizon)**removed
                lower = relative_upper / (repeated_abundance(minima) * loss)
                key = (s, fourth, removed)
                if lower <= 1:
                    candidates[key] = (horizon, minima)
                    continue
                if removed == 2:
                    continue
                limit = 1 / (lower - 1)
                last = limit.numerator // limit.denominator
                if last < first:
                    continue
                if last >= primes[-1] or last - first > 10_000:
                    _, possible = search((q, s), fourth, minima, loss, removed)
                    if possible:
                        candidates[key] = (horizon, minima)
                    continue
                # The only retained additional simple costs one. Allow
                # its successor every odd factor in the known support.
                for p in primes[bisect_left(primes, first):bisect_right(primes, last)]:
                    if p % 4 != 1 or p in (*fixed_bases, q, s) or forbidden(p):
                        continue
                    quotient = (p + 1) // 2
                    for factor in (*fixed_bases, q, s, *simple_prefix):
                        while quotient % factor == 0:
                            quotient //= factor
                    if quotient == 1:
                        candidates[key] = (horizon, minima)
                        break
    print(f'Checked bounded supports, leaving {len(candidates)} deletion intervals.')

    trial_primes = tuple(p for p in primes_below(500_001) if p != 2)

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
        prefix = {241, 397, fourth}
        forced = set()
        stack = list(certified_odd_factors(base**exponent + 1).items())
        while stack:
            p, multiplicity = stack.pop()
            if p in reserved:
                return True
            if p in repeated_bases:
                continue
            if multiplicity > 1 or (p <= fourth and p not in prefix):
                return True
            if p in forced or p in prefix:
                continue
            forced.add(p)
            if len(forced) + len(prefix) > 5:
                return True
            stack.extend(certified_odd_factors(p + 1).items())
        return False

    checked = 0
    refined = 0
    for (s, fourth, removed), (horizon, minima) in candidates.items():
        q = known_extra[fourth]
        minima = minima.copy()
        for p, e in minima.items():
            while e < 14 and (forbidden(pow(p, e, modulus))
                              or impossible_power(p, e, fourth, (*fixed_bases, q, s))):
                e += 1
            minima[p] = e
        loss = abundance(horizon)**removed
        scanned, possible = search((q, s), fourth, minima, loss, removed)
        checked += scanned
        if not possible:
            continue
        refined += 1
        assert s in (181, 1861, 4951, 9901, 19801), (s, fourth)
        driver = 181 if s == 181 else 61 if s == 1861 else 199
        assert minima[driver] == 2
        # e61=3 supplies 7. e61=4 forces 29 along the known simple
        # chain, with none of its nodes in the repeated support.
        minima[driver] = 5 if driver == 61 else 3
        scanned, possible = search((q, s), fourth, minima, loss, removed)
        checked += scanned
        assert not possible, (s, fourth, removed, 'higher exponent')
        del minima[driver]
        scanned, possible = search((q, s), fourth, minima, loss, removed, fixed_power=driver**2)
        checked += scanned
        assert not possible, (s, fourth, removed, 'exponent two')
    print(f'Closed {refined} final splits and checked {checked} forest states after successor filtering.')


def main():
    check_fourth_1681()
    check_simple_fourths()
    print('Prefix (121, 241, 397) requires eight repeated bases.')


if __name__ == '__main__':
    main()
