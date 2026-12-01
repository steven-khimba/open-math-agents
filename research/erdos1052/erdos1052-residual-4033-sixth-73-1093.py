"""Certify six repeated bases after (73, 1093).

Use --replay-frontier to recheck the prerequisite five-base result and
third-component frontier, then run the segmented exclusions of the two fixed
third branches. The default checks the six-base certificates on that frontier.
"""

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import lcm, prod
from pathlib import Path
from runpy import run_path


FIXED_THIRDS = (1297, 1681)
# Third component, forced repeated base, and cutoff for the unknown base.
VARIABLE_CASES = (
    (1153, 577, 100_000), (1201, 601, 50_000), (1213, 607, 50_000), (1237, 619, 10_000),
    (1321, 661, 10_000), (1381, 691, 10_000), (1453, 727, 10_000), (1531, 383, 3_000),
    (1621, 811, 5_000), (1657, 829, 50_000), (1753, 877, 5_000), (1873, 937, 5_000),
    (1933, 967, 5_000), (1993, 997, 5_000), (2017, 1009, 5_000), (2137, 1069, 5_000),
)


def abundance(value):
    return Fraction(value + 1, value)


def check_fixed_supports():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    primes_below = gaps['primes_below']

    target = residual['TARGET']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    bases = (37, 109, 547)
    prefix = (73, 1093)

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def factors(base, exponent, *primes):
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def forest(extras, minima, loss, removed, fixed=1, third=1093, fixed_simples=prefix):
        upper = target / fixed
        lower = upper / (prod(abundance(p**e) for p, e in minima.items()) * loss)
        return residual['forest_interval']((*bases, *extras), lower, upper, 7 - removed, set(),
                                          lambda p: p > third and not forbidden(p) and pure['could_be_prime'](p),
                                          simple_prefix=fixed_simples)

    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(1093) == {1093: 1} and factor_counts(1094) == {2: 1, 547: 1}
    assert 73 < 547 < 1093 and 2**18 + 1 == 5 * 13 * 37 * 109
    assert 37 + 1 == 2 * 19
    # Even when one extra base is 19, exponent three at 37 would need
    # both 31 and 43 repeated. Each is below the first component.
    assert factor_counts(37**3 + 1) == {2: 1, 19: 1, 31: 1, 43: 1}
    assert 31 < 43 < 73
    factors(109, 4, 41, 1721441)
    assert forbidden(41) and forbidden(1721441)
    factors(547, 1, 137)
    assert forbidden(547**2)
    factors(547, 4, 41, 113)
    factors(547, 8, 17)
    assert 73 < 113 < 137 < 1093
    assert forbidden(17)
    assert forbidden(11) and forbidden(59) and forbidden(29)
    factors(11, 2, 61)
    factors(11, 4, 7321)
    assert 61 < 73 and forbidden(7321)
    factors(41, 2, 29)
    assert 29 < 73
    factors(383, 4, 17)
    assert forbidden(383) and forbidden(383**2)
    factors(59, 2, 1741)
    factors(59, 4, 17)
    assert forbidden(1741)
    factors(29, 2, 421)
    factors(29, 4, 353641)
    assert factor_counts(151) == {151: 1} and (353641 + 1) % 151 == 0
    assert 73 < 151 < 421 < 1093

    # With exactly five repeats, deleting both extra bases if both are
    # at least 2600 leaves a simple forest with small abundance loss.
    checked = 0
    for removed in range(6):
        loss = abundance(2600**2)**2 * abundance(2 * 2600 - 1)**removed
        n, possible = forest((), {37: 16, 109: 32, 547: 16}, loss, removed)
        checked += n
        assert not possible, removed
    print(f'At least one extra base is below 2600 ({checked} forest states).')

    # Fix the smaller extra base a, and bound a larger extra b by 2M.
    # Low valuations at a=11,41,383 are excluded by the forced factors
    # above, none of which can be b or an allowable simple destination.
    # Valuation two at 109 needs both 41 and 1721441, valuation three
    # needs 17 and 97, and valuation four needs 1601. With b >= 2M,
    # only valuation four with a=1601 can lower the floor below 32.
    checked = 0
    for a in primes_below(2600):
        if a in (2, *reserved, *bases, *prefix):
            continue
        minima = {37: 5 if a == 19 else 8 if a == 17 else 16, 109: 16 if a == 1601 else 32,
                  547: 3 if a == 137 else 8 if a == 17 else 16, a: {11: 8, 41: 4, 383: 8}.get(a, 2)}
        for p, e in minima.items():
            while p**e <= 1093 or forbidden(pow(p, e, modulus)):
                e += 1
            minima[p] = e
        for removed in range(6):
            loss = abundance(2_000_000**2) * abundance(3_999_999)**removed
            n, possible = forest((a,), minima, loss, removed)
            checked += n
            assert not possible, (a, removed)
    print(f'Both extra bases are below 2,000,000 ({checked} forest states).')

    # These third components force both additional bases. None of the
    # repeated powers can return 109, and all required 31 copies must
    # come from the remaining simple budget.
    assert factor_counts(1297) == {1297: 1} and factor_counts(1298) == {2: 1, 11: 1, 59: 1}
    assert 1681 == 41**2 and factor_counts(1682) == {2: 1, 29: 2}
    assert all(v % 109 for v in (74, 1094, 1298, 1682))
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for p in (37, 547, 11, 59, 41, 29):
        assert not any(pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus)) for e in range(period))
    cases = ((1297, (11, 59), {37: 16, 109: 32, 547: 16, 11: 8, 59: 8}, 1, (*prefix, 1297)),
             (1681, (41, 29), {37: 16, 109: 32, 547: 16, 29: 8}, abundance(1681), prefix))
    assert tuple(third for third, *_ in cases) == FIXED_THIRDS
    for third, extras, minima, fixed, fixed_simples in cases:
        slots = 7 - len(fixed_simples)
        horizon = 2 * 109**((31 + slots - 1) // slots) - 1
        checked = 0
        for removed in range(1, slots + 1):
            n, possible = forest(extras, minima, abundance(horizon)**removed, removed, fixed, third, fixed_simples)
            checked += n
            assert not possible, (third, removed)
        print(f'(73, 1093, {third}) requires at least six repeats ({checked} forest states).')



def check_variable_supports():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    primes_below = gaps['primes_below']
    target = residual['TARGET']
    bases = (37, 109, 547)
    prefix = (73, 1093)
    reserved = residual['RESERVED']
    modulus = prod(reserved)

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def factors(base, exponent, *primes):
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def forest(third, extras, minima, loss, removed):
        lower = target / (prod(abundance(p**e) for p, e in minima.items()) * loss)
        cost = 4 if third == 1531 and removed == 2 else 7 - removed
        return residual['forest_interval']((*bases, *extras), lower, target, cost, set(),
                                          lambda p: p > third and not forbidden(p) and pure['could_be_prime'](p),
                                          simple_prefix=(*prefix, third))

    # Exactly five repeats leave seven units of simple cost. Third 1531
    # costs two, so parity forces exactly two simple vertices after it.
    # Other simple thirds in this frontier leave at most four vertices.
    for third, q, cutoff in VARIABLE_CASES:
        assert factor_counts(third) == {third: 1} and 137 < q < min(third, 1601)
        assert factor_counts(third + 1) == {2: 2 if third == 1531 else 1, q: 1}
        assert third % 109 not in (1, 108) and q % 109 not in (1, 108)
        assert cutoff > 1601
    assert all(p % 109 not in (1, 108) for p in prefix)

    # The forced base q cannot supply 109. The one modular exception
    # is 601, whose returning exponents have valuation one and would
    # require both 313 and 577, neither present in the prefix or support.
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for q in (37, 547, 1601, *(q for _, q, _ in VARIABLE_CASES if q != 601)):
        assert not any(pow(q, e, 109) == 108 and not forbidden(pow(q, e, modulus)) for e in range(period))
    assert all(e % 4 == 2 for e in range(period) if pow(601, e, 109) == 108)
    factors(601, 2, 313, 577)
    assert 73 < 313 < 577 < 1093

    # Exponent floors at q when the final base s is above the displayed
    # case cutoff. Forced destinations below the cutoff cannot be s.
    floors = {383: 8, 577: 8, 601: 32, 607: 4, 619: 4, 829: 8, 877: 8}
    for q, e, primes in ((383, 4, (17,)), (577, 1, (17,)), (577, 4, (41,)),
                         (601, 4, (41,)), (601, 8, (17,)), (601, 16, (97,)),
                         (607, 1, (19,)), (829, 2, (17,)), (829, 4, (236150096041,)),
                         (877, 1, (439,)), (877, 4, (41912953,))):
        factors(q, e, *primes)
    assert all(forbidden(q**e) for q, e in ((383, 1), (383, 2), (577, 2), (601, 1), (607, 2),
                                            (619, 1), (619, 2), (829, 1), (877, 2)))
    assert 236150096041 > 2_000_000 and forbidden(236150096041)
    assert 41912953 > 2_000_000 and (41912953 + 1) % 229 == 0 and 229 < 1093
    assert factor_counts(229) == {229: 1}

    # By the global bound, s < 2M. Complete lifts of x^108=1 modulo
    # 109^4 show its baseline return is <=3. Each LTE increment needs a
    # distinct primitive simple p congruent to 1 modulo109. None of the
    # fixed bases or prefix simples can be p. Every such p consumes a
    # slot without returning 109. For n slots, debt D, and baseline b,
    # some simple returns >= ceil((D-b)/n), since extra lifts remove slots.
    roots, root_modulus = list(range(1, 109)), 109
    for _ in range(3):
        larger = root_modulus * 109
        roots = [r + i * root_modulus for r in roots for i in range(109)
                 if pow(r + i * root_modulus, 108, larger) == 1]
        root_modulus = larger
    assert root_modulus > 2_000_000
    assert all(factor_counts(r) != {r: 1} for r in roots if 1 < r < 2_000_000)
    prime_roots = {r: next((e for e in range(1, 55) if pow(r, e, 109) == 108), None) for r in range(109)}
    primes = tuple(primes_below(500_001))

    @cache
    def certified_odd_factors(value):
        value >>= residual['twos'](value)
        counts = {}
        for p in primes:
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

    def impossible_power(base, exponent, third, repeated_bases):
        fixed_simple = {*prefix, third}
        forced = set()
        stack = list(certified_odd_factors(base**exponent + 1).items())
        while stack:
            p, multiplicity = stack.pop()
            if p in reserved:
                return True
            if p in repeated_bases:
                continue
            if multiplicity > 1 or (p <= third and p not in fixed_simple):
                return True
            if p in forced or p in fixed_simple:
                continue
            forced.add(p)
            if sum(residual['twos'](q + 1) for q in forced) + 2 + residual['twos'](third + 1) > 7:
                return True
            stack.extend(certified_odd_factors(p + 1).items())
        return False

    for third, q, cutoff in VARIABLE_CASES:
        slots = 2 if third == 1531 else 4
        # When s >= cutoff, e109 >=32. Delete s, a simple returning
        # many copies of 109, every simple supplier of s, and their
        # simple ancestors. At least one deletion costs <=A(horizon);
        # every other deletion costs <=A(2*cutoff-1).
        horizon = 2 * 109**((28 + slots - 1) // slots) - 1
        assert horizon >= 2 * cutoff - 1
        large_minima = {37: 16, 109: 32, 547: 16, q: floors.get(q, 2)}
        checked = 0
        for removed in range(1, slots + 1):
            loss = abundance(cutoff**2) * abundance(2 * cutoff - 1)**(removed - 1) * abundance(horizon)
            count, possible = forest(third, (q,), large_minima, loss, removed)
            checked += count
            assert not possible, (third, removed)

        provisional = []
        for s in primes_below(cutoff):
            if s in (2, *reserved, *bases, *prefix, third, q):
                continue
            # At 37, even when s=19, the exponent-three successor
            # needs two further repeated bases below 73 (31 and 43).
            minima = {37: 5 if s == 19 else 8 if s == 17 else 16, 109: 16 if s == 1601 else 32,
                      547: 3 if s == 137 else 8 if s == 17 else 16, q: 2, s: 2}
            for p, e in minima.items():
                while p**e <= third or forbidden(pow(p, e, modulus)):
                    e += 1
                minima[p] = e
            exponent = prime_roots[s % 109]
            baseline = 0
            if exponent is not None and s != 1601:
                baseline = 1
                while pow(s, exponent, 109**(baseline + 1)) == 109**(baseline + 1) - 1:
                    baseline += 1
            horizon = 2 * 109**((minima[109] - 1 - baseline + slots - 1) // slots) - 1
            for removed in range(1, slots + 1):
                count, possible = forest(third, (q, s), minima, abundance(horizon)**removed, removed)
                checked += count
                if possible:
                    provisional.append((s, removed, horizon, minima.copy()))
        for s, removed, horizon, minima in provisional:
            for p, e in minima.items():
                while e < 14 and (forbidden(pow(p, e, modulus)) or impossible_power(p, e, third, (*bases, q, s))):
                    e += 1
                minima[p] = e
            count, possible = forest(third, (q, s), minima, abundance(horizon)**removed, removed)
            checked += count
            assert not possible, (third, q, s, removed)
        print(f'(73, 1093, {third}) requires at least six repeats ({checked} forest states).', flush=True)



def replay_frontier():
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    prefixes = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    fifth = run_path(str(directory / 'erdos1052-residual-4033-fifth-73.py'))
    fifth['verify']((1093,))
    prefixes['verify_strong_connectivity'](residual)
    start = (73, 1093)
    expected = tuple(sorted((*FIXED_THIRDS, *(third for third, _, _ in VARIABLE_CASES))))
    verifier = prefixes['verify_prefixes']
    arguments = (residual, gaps['primes_below'], binary['factor_counts'], 1_500_000)
    survivors = verifier([start], *arguments, prefix_length=3, require_strong=True, minimum_repeated=5)
    assert tuple(branch[-1] for branch in survivors[start]) == expected
    print(f'{start}: verified the {len(expected)} third components.', flush=True)
    return verifier, arguments


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--replay-frontier', action='store_true',
                        help='Verify the prerequisites and replay the two fixed segmented exclusions.')
    options = parser.parse_args()
    if options.replay_frontier:
        verifier, arguments = replay_frontier()
    check_fixed_supports()
    check_variable_supports()
    if options.replay_frontier:
        starts = [(73, 1093, third) for third in FIXED_THIRDS]
        assert not verifier(starts, *arguments, require_strong=True, minimum_repeated=6,
                            segment_limit=250_000_000, factor_limit=1_000_000_000_000)


if __name__ == '__main__':
    main()
