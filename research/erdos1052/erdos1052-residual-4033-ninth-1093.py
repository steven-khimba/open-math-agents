"""Exclude exactly eight repeated bases at the 1093 simple fourths that force one extra base.

Uses the fourth interval from --fourth-after-121-157-1093 and the eight-base
bound from erdos1052-residual-4033-eighth-1093.py. All primes in that interval
are considered, including fourths not on the sharper fourth frontier.
"""

from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction
from functools import cache
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true',
                        help='also replay the one-new-base and zero-new-base fourths')
    args = parser.parse_args()
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    primes_below = gaps['primes_below']
    forest = residual['forest_interval']
    bases = (11, 37, 61, 79, 109, 547)
    prefix = (157, 1093)
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    target = residual['TARGET'] / abundance(121)
    bound = 100_000_000

    def forbidden(w):
        return any((w + 1) % p == 0 for p in reserved)

    def allowed(w):
        return w % 12 == 1 and not forbidden(w)

    def factors(base, exponent, *primes):
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(base, exponent, p) == p - 1

    def chain(*primes):
        for p, q in zip(primes, primes[1:]):
            assert factor_counts(q) == {q: 1} and (p + 1) % q == 0

    # Exactly eight repeats and the three fixed simple vertices force
    # twelve components by even parity. Every successor costs one dyadic
    # unit, leaving precisely one further simple prime.
    cases = []
    for w in primes_below(325454):
        if w < 162601 or not allowed(w):
            continue
        returns = factor_counts(w + 1)
        extra = set(returns) - {2, *bases, *prefix}
        if len(extra) == 1:
            cases.append((w, extra.pop(), returns))
    assert len(cases) == 938

    # The lower exponent floors when the unknown extra s is large. The
    # preceding simple vertices do not supply 109. The simple fourth
    # supplies at most two copies of 109 because its successor is small.
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 121 == 11**2 and 122 == 2 * 61
    assert factor_counts(158) == {2: 1, 79: 1}
    assert factor_counts(1094) == {2: 1, 547: 1}
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert all(p % 109 not in (1, 108) for p in prefix)
    assert 2 * 109**3 - 1 > 325453
    assert factor_counts(37 + 1) == {2: 1, 19: 1} and 37**3 < 162601 and 61**2 < 162601
    assert 325454 < 1021793
    factors(61, 4, 6922921)
    chain(6922921, 93553, 29)
    factors(61, 5, 31, 1238411)
    factors(61, 6, 1861, 13842121)
    factors(61, 7, 31)
    factors(61, 8, 17, 12401)
    factors(61, 10, 41, 1861)
    assert forbidden(61**3) and forbidden(61**9)
    assert all(forbidden(p) for p in (1238411, 1861, 13842121, 17, 12401, 41))
    assert forbidden(79) and forbidden(547**2) and 79**2 < 162601
    factors(79, 2, 3121)
    factors(79, 4, 41, 433)
    factors(79, 8, 17, 97)
    factors(79, 16, 1021793)
    assert all(forbidden(p) for p in (3121, 41, 433, 17, 97, 1021793))
    factors(109, 4, 41, 1721441)
    assert forbidden(1721441)
    factors(547, 1, 137)
    factors(547, 4, 41, 113)
    factors(547, 8, 17)
    assert 121 < 137 < 157 and 113 < 121
    low_61 = {29, 93553, 6922921}

    trial_primes = (2, *primes_below(500_001))

    @cache
    def certified_factors(value):
        # If trial division exhausts its bound, leave the cofactor out.
        # All consumers requiring complete factorization have value below
        # the square of the trial bound and check it explicitly.
        found = {}
        for p in trial_primes:
            if p*p > value:
                if value > 1:
                    found[value] = 1
                break
            if value % p == 0:
                exponent = 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                found[p] = exponent
        return found

    def large_minima(w, q, returns, relative):
        minima = {37: 5 if q == 19 else 8 if q == 17 else 16,
                  61: 4 if q in low_61 else 7 if q == 31 else 11,
                  79: 6 if q == 3121 else 32, 109: 16 if q == 1601 else 32,
                  547: 3 if q == 137 else 8 if q == 17 else 16, q: 2}
        known = {*bases, q, *prefix, w}
        threshold = 1 / (relative - 1)
        powers = {}
        for p, e in minima.items():
            e = max(e, returns.get(p, 0))
            while True:
                value = p**e
                if value <= threshold or value <= w or not allowed(value):
                    e += 1
                    continue
                if e < 16:
                    divisors = certified_factors(value + 1)
                    if (returns.get(11, 0) + divisors.get(11, 0) > 2
                        or any(returns.get(a, 0) + divisors.get(a, 0) > 1 for a in (*prefix, w))):
                        e += 1
                        continue
                    unknown = set(divisors) - known - {2}
                    must_repeat = {x for x in unknown if x <= w or x % 4 != 1 or forbidden(x) or divisors[x] > 1}
                    if len(unknown) > 2 or len(must_repeat) > 1 or any(x < bound for x in must_repeat):
                        e += 1
                        continue
                powers[p] = value
                break
        return powers

    def scan_forest(w, extras, powers, loss, removed=0, fixed=1):
        upper = target / fixed
        lower = upper / (prod(abundance(p) for p in powers.values()) * loss)
        return forest((*bases, *extras), lower, upper, 4 - removed, set(),
                      lambda p: p > w and allowed(p) and pure['could_be_prime'](p), simple_prefix=(*prefix, w))

    large_checked = 0
    large_splits = set()
    # Delete s >= bound and the sole further simple if it supplies s.
    for w, q, returns in cases:
        relative = target / prod(abundance(p) for p in (*prefix, w))
        if relative <= 1 or returns.get(11, 0) > 2 or any(returns.get(p, 0) > 1 for p in prefix):
            continue
        powers = large_minima(w, q, returns, relative)
        for removed in (0, 1):
            loss = abundance(bound**2) * abundance(2 * bound - 1)**removed
            scanned, possible = scan_forest(w, (q,), powers, loss, removed)
            large_checked += scanned
            if not possible:
                continue
            large_splits.add((w, q, removed))
            assert removed == 0 and powers[q] == q*q
            larger = {**powers, q: q**3}
            scanned, possible = scan_forest(w, (q,), larger, loss)
            large_checked += scanned
            assert not possible, (w, q, 'higher exponent')
            del larger[q]
            scanned, possible = scan_forest(w, (q,), larger, loss, fixed=q*q)
            large_checked += scanned
            assert not possible, (w, q, 'exponent two')
    assert large_splits == {(216037, 991, 0), (253417, 11519, 0), (311173, 991, 0)}
    print(f'Checked {large_checked} forest states to bound the eighth base below {bound}.')

    # Verify the bound of five on every possible baseline return using
    # complete lifts of the roots of x^108=1 modulo 109^6.
    roots, root_modulus = list(range(1, 109)), 109
    for _ in range(5):
        larger = root_modulus * 109
        roots = [r + i * root_modulus for r in roots for i in range(109)
                 if pow(r + i * root_modulus, 108, larger) == 1]
        root_modulus = larger
    assert root_modulus > bound and [r for r in roots if r < bound] == [1]

    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def return_phases(p):
        return tuple(e for e in range(period)
                     if pow(p, e, 109) == 108 and not forbidden(pow(p, e, modulus)))

    assert all(not return_phases(p) for p in (37, 61, 547, 1601, 17, 97, 41, 1721441))
    assert all(e % 4 == 2 for p in (79, 3121) for e in return_phases(p))
    factors(3121, 2, 101)
    assert 101 < 121 and 1601 % 109 != 1 and all(p % 109 != 1 for p in bases)

    # Apply the primitive-factor budget. For e109>=32, each of the at
    # most three repeated returners (79,q,s) can lift at most four times:
    # q and s, the fixed fourth, and the one remaining simple comprise
    # all possible recipients p=1 mod109. This gives <=27 copies in all.
    # After the seed and fourth, the remaining simple must supply 109 and
    # hence cannot itself be a primitive root recipient. That removes one
    # slot per supplier and forces at least five copies from this simple.
    # For valuations 3 or 4 at 109, the additional bases 17,97 or 1601
    # reduce the number of admissible repeated returners to zero or one.
    # At valuation 4, 79 could return if the other extra is 3121, but that
    # extra itself cannot then return because it would force absent 101.
    # The one possible valuation-2 support {41,1721441} is tested directly.
    horizon = 2 * 109**5 - 1
    cap = 200_000_000
    assert cap + 1 < horizon < trial_primes[-1]**2

    def supported_factors(value, known, returns, fixed_prefix):
        assert value + 1 < trial_primes[-1]**2
        divisors = certified_factors(value + 1)
        if divisors.get(11, 0) + returns.get(11, 0) > 2:
            return None
        if any(divisors.get(p, 0) + returns.get(p, 0) > 1 for p in fixed_prefix):
            return None
        return set(divisors) - known - {2}

    def least_power(p, returns, w):
        exponent = max(2, returns.get(p, 0), 3 if p == 37 else 4 if p == 109 else 2)
        value = p**exponent
        while value <= w or not allowed(value):
            value *= p
        return value

    def bounded_minima(w, q, returns, known, s=None):
        powers = {}
        specials = set()
        for p in (*bases[1:], q, *((s,) if s is not None else ())):
            value = least_power(p, returns, w)
            while True:
                if allowed(value):
                    if value > cap:
                        break
                    unknown = supported_factors(value, known, returns, (*prefix, w))
                    if unknown is not None:
                        if not unknown:
                            break
                        if len(unknown) == 1:
                            specials.update(unknown)
                value *= p
            powers[p] = value
        return powers, specials

    special_splits = set()
    low_phase = set()
    # After removing the sole simple, all low powers can only have known
    # supported successors or force the unique unknown eighth base s.
    # When no known power forces s, enumerate the unknown power itself
    # on the necessary interval and test whether its successor is supported.
    for w, q, returns in cases:
        relative = target / prod(abundance(p) for p in (*prefix, w))
        if relative <= 1 or returns.get(11, 0) > 2 or any(returns.get(p, 0) > 1 for p in prefix):
            continue
        known = {*bases, q, *prefix, w}
        powers, specials = bounded_minima(w, q, returns, known)
        ratio = relative / (prod(abundance(p) for p in powers.values()) * abundance(horizon))
        assert ratio > 1, (w, q)
        first = max(w + 1, int(1 / (relative - 1)) + 1)
        last = int(1 / (ratio - 1))
        assert last + 1 < horizon, (w, q)
        if last >= first:
            for s in trial_primes[:bisect_right(trial_primes, isqrt(last))]:
                if s in (2, *reserved, *known):
                    continue
                value = s*s
                while value < first:
                    value *= s
                while value <= last:
                    if allowed(value):
                        assert supported_factors(value, known, returns, (*prefix, w)) != set(), (w, q, value)
                    value *= s
        if q == 41:
            # This is the only low-phase support not covered by the horizon.
            # Let the simple successor range over the full fixed support.
            s = 1721441
            low_phase.add(w)
            # The bound here cannot discard a low power merely because it
            # supplies the unknown-sized simple. Use only a trial floor
            # allowing one additional simple destination above w.
            support = known | {s}
            powers_low = {}
            for p in (*bases[1:], q, s):
                value = least_power(p, returns, w)
                while True:
                    if allowed(value):
                        if value > cap:
                            break
                        unknown = supported_factors(value, support, returns, (*prefix, w))
                        if unknown is not None and (not unknown or (len(unknown) == 1
                           and all(x > w and allowed(x) and certified_factors(value + 1)[x] == 1 for x in unknown))):
                            break
                    value *= p
                powers_low[p] = value
            scanned, possible = scan_forest(w, (q, s), powers_low, Fraction(1))
            assert not possible, (w, q, s, scanned)
            specials.discard(s)
        for s in specials:
            if s in (2, *reserved, *known) or s >= bound:
                continue
            supported, _ = bounded_minima(w, q, returns, known | {s}, s)
            if relative > abundance(horizon) * prod(abundance(p) for p in supported.values()):
                continue
            special_splits.add((w, q, s))
            driver = 61 if s == 6922921 else q
            lower_power = supported[driver]
            assert abundance(lower_power) > relative, (w, q, s, 'minimum exponent')
            supported[driver] *= driver
            assert relative > abundance(horizon) * prod(abundance(p) for p in supported.values()), (w, q, s)
    assert low_phase == {205081}
    assert len(special_splits) == 9
    print(f'Checked {len(cases)} supports, {len(special_splits)} finite splits and the low-valuation case.')
    print('Every simple fourth after (121, 157, 1093) forcing one new base requires at least nine repeats.')

    if args.replay:
        verifier = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
        verifier['verify_strong_connectivity'](residual)
        starts = [(121, *prefix, fourth) for fourth, _, _ in cases]
        for offset in range(0, len(starts), 64):
            survivors = verifier['verify_prefixes'](
                starts[offset:offset + 64], residual, primes_below, factor_counts, 400_000,
                segment_limit=200_000_000, factor_limit=500_000_000_000,
                require_strong=True, minimum_repeated=9,
            )
            assert not survivors, survivors

        # With eight or more repeated bases and three fixed simple
        # vertices, even parity forces twelve unit-cost components.
        run_path(str(directory / 'erdos1052-residual-4033-eighth-1093.py'), run_name='__main__')
        for fourth, factor_limit in ((167017, 500_000_000_000), (171757, 5_000_000_000_000)):
            survivors = verifier['verify_prefixes'](
                [(121, *prefix, fourth)], residual, primes_below, factor_counts, 1_500_000,
                segment_limit=200_000_000, factor_limit=factor_limit,
                require_strong=True, minimum_repeated=8, unit_cost_only=True,
            )
            assert not survivors, survivors


if __name__ == '__main__':
    main()
