"""Exactly seven repeated bases are impossible after (121, 241, 361).

Run erdos1052-residual-4033-prefix.py --fourth-after-121-241 for the
fourth-component frontier used below.
"""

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
    reserved = (3, 5, 7, 11, 13)
    modulus = prod(reserved)
    fixed_bases = (19, 37, 61, 109, 181)
    target = residual['TARGET'] / (abundance(121) * abundance(361))
    bound = 100_000

    def forbidden(value):
        return any((value + 1) % p == 0 for p in reserved)

    def permitted_simple(value, fourth):
        return value > fourth and not forbidden(value) and pure['could_be_prime'](value)

    def verify_forced_factors(base, valuation, *factors):
        for p in factors:
            assert factor_counts(p) == {p: 1}
            assert pow(base, 1 << valuation, p) == p - 1

    # The prefix forces six bases and uses both copies of 11. Odd exponent
    # at 181 is prohibited, and valuation 1 needs 16381 or 8191 repeated.
    # Valuations 2 and 3 each need two extra repeated bases. At 109,
    # valuations 2 and 3 also need two extras and valuation 4 needs 1601.
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert 2**18 + 1 == 5 * 13 * 37 * 109
    assert 121 == 11**2 and 122 == 2 * 61
    assert factor_counts(241) == {241: 1} and 242 == 2 * 11**2
    assert 361 == 19**2 and 362 == 2 * 181
    assert max(fixed_bases) < 241 and 61 < 121 < 181
    assert (181 + 1) % 7 == 0
    assert factor_counts(181**2 + 1) == {2: 1, 16381: 1}
    assert factor_counts(16382) == {2: 1, 8191: 1} and residual['twos'](8192) > residual['COST']
    for base, valuation, factors in ((181, 2, (1777, 301993)), (181, 3, (17, 2801)),
                                     (109, 2, (41, 1721441)), (109, 3, (17, 97)),
                                     (109, 4, (1601,)), (61, 1, (1861,))):
        verify_forced_factors(base, valuation, *factors)
        assert all(forbidden(p) for p in factors)
    assert 37**3 + 1 == 2 * 19 * 31 * 43 and factor_counts(31) == {31: 1} and factor_counts(43) == {43: 1}
    assert (61**3 + 1) % 7 == 0

    # If the seventh base were >= bound, delete its component and all simple
    # suppliers to it and their simple ancestors. The fixed terminal 241 remains.
    checked = 0
    for removed in range(5):
        loss = abundance(bound**2) * abundance(2 * bound - 1)**removed
        minima = {37: 5, 61: 4, 109: 32, 181: 16}
        scanned, possible = forest_interval(fixed_bases, target / (loss * repeated_abundance(minima)), target,
                                           5 - removed, set(), lambda p: permitted_simple(p, 361),
                                           simple_prefix=(241,))
        checked += scanned
        assert not possible, removed
    print(f'Excluded a seventh base at least {bound} in {checked} forest states.')

    # Since a factor of the fourth successor is below the fourth component, all
    # its factors outside the fixed support must be repeated. Fourth 3481=59^2
    # needs two extra bases (59 and 1741), so it already gives at least eight.
    forced_extra = {2797: 1399, 2857: 1429, 2917: 1459, 3061: 1531, 3517: 1759,
                    3721: 1861, 3733: 1867, 4057: 2029, 4177: 2089, 4933: 2467}
    assert 3481 == 59**2 and factor_counts(59) == {59: 1}
    assert factor_counts(3482) == {2: 1, 1741: 1} and 361 < 1741 < 3481
    assert factor_counts(4513) == {4513: 1} and factor_counts(4514) == {2: 1, 37: 1, 61: 1}
    assert 3721 == 61**2
    for fourth, extra in forced_extra.items():
        assert 361 < extra < fourth and extra not in fixed_bases
        if fourth != 3721:
            assert factor_counts(fourth) == {fourth: 1}
        assert factor_counts(fourth + 1) == {2: 1, extra: 1}
    assert all(value % 109 not in (1, 108) for value in (241, 4513, *forced_extra))

    # Just one repeated supplier can send 109. Of the fixed repeated bases,
    # only 181 can send it, and that needs e=2 mod 4 and therefore a seventh
    # base of 8191 or 16381. Neither seventh base can send 109 in that case.
    period = lcm(*(p - 1 for p in (*reserved, 109)))
    for source in (37, 61):
        assert not any(pow(source, e, 109) == 108 and not forbidden(pow(source, e, modulus))
                       for e in range(period))
    assert 122 % 109 and 362 % 109
    assert all(e % 4 == 2 for e in range(period) if pow(181, e, 109) == 108)
    assert all(pow(8191, e, 109) != 108 for e in range(108))
    assert all(e % 2 for e in range(108) if pow(16381, e, 109) == 108)
    assert all(p % 436 != 1 for p in (8191, 16381))

    def search(extra, fourth, minima, loss, removed, fixed_181=False):
        upper = target
        prefix = (241, fourth)
        minima = minima.copy()
        if fourth == 3721:
            upper /= abundance(fourth)
            prefix = (241,)
            del minima[61]
        if fixed_181:
            upper /= abundance(181**2)
            del minima[181]
        return forest_interval((*fixed_bases, extra), upper / (repeated_abundance(minima) * loss), upper,
                               5 - removed, set(), lambda p: permitted_simple(p, fourth), simple_prefix=prefix)

    # If the one repeated supplier sends h=h0+j copies of 109, LTE gives
    # j=v109(e) and h0=v109(q^e0+1), with e0 the least exponent sending 109.
    # For i=1..j, the primitive-factor budget in erdos1052-compressed-suppliers.md
    # uses Bang-Zsigmondy at index 2^(1+v2(e))*109^i to give a distinct
    # primitive divisor of q^e+1 congruent to 1 mod109. None can be a repeated
    # base: the fixed bases are all below 219, and for q=181 the optional
    # repeated base is 8191 or 16381 and neither is 1 mod436. These simple
    # divisors use j of the n slots beyond the prefix and cannot send 109.
    # With h0<=3, at least required-3-j returns must come from n-j simple
    # vertices, forcing one valuation >=ceil((required-3)/n).
    checked = 0
    survivors = []
    for extra in primes_below(bound):
        if extra in (2, 241, *reserved, *fixed_bases):
            continue
        for source in (extra, 181):
            least = next((e for e in range(1, 55) if pow(source, e, 109) == 108), None)
            assert least is None or pow(source, least, 109**4) != 109**4 - 1
        fourths = (4513, *(fourth for fourth, base in forced_extra.items() if base == extra))
        for fourth in fourths:
            minima = {37: 5, 61: 2 if extra == 1861 else 4, 109: 16 if extra == 1601 else 32,
                      181: 2 if extra in (8191, 16381) else 16, extra: 2}
            for p, e in minima.items():
                while (not (fourth == 3721 and p == 61) and p**e <= fourth) or forbidden(pow(p, e, modulus)):
                    e += 1
                minima[p] = e
            required = minima[109] - 1
            slots = 4 if fourth == 3721 else 3
            return_bound = (required - 3 + slots - 1) // slots
            horizon = 2 * 109**return_bound - 1
            for removed in range(1, slots + 1):
                scanned, possible = search(extra, fourth, minima, abundance(horizon)**removed, removed)
                checked += scanned
                if possible:
                    survivors.append((extra, fourth, removed, horizon, minima.copy()))
    assert len(survivors) == 39
    print(f'Checked {checked} initial deletion states, leaving {len(survivors)} intervals.')

    trial_primes = tuple(p for p in primes_below(500_001) if p != 2)

    @cache
    def certified_odd_factors(value):
        # Unfactored cofactors only weaken the resulting successor test.
        value >>= residual['twos'](value)
        factors = {}
        for p in trial_primes:
            if p*p > value:
                if value > 1:
                    factors[value] = 1
                break
            if value % p == 0:
                exponent = 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                factors[p] = exponent
        return factors

    def impossible_power(base, exponent, fourth, repeated_bases):
        prefix = {241} if fourth == 3721 else {241, fourth}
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
    final = []
    for extra, fourth, removed, horizon, minima in survivors:
        for p, e in minima.items():
            if fourth == 3721 and p == 61:
                continue
            while e < 12 and (forbidden(pow(p, e, modulus))
                              or impossible_power(p, e, fourth, (*fixed_bases, extra))):
                e += 1
            minima[p] = e
        scanned, possible = search(extra, fourth, minima, abundance(horizon)**removed, removed)
        checked += scanned
        if possible:
            final.append((extra, fourth, removed, horizon, minima))
    assert {(extra, fourth, removed) for extra, fourth, removed, _, _ in final} == {(8191, 4513, 1), (16381, 4513, 1)}
    print(f'Checked {checked} successor-filtered forest states, leaving {len(final)} final intervals.')

    # The remaining abundance permits neither e181>=3 nor e181=2 with its
    # exact factor removed from both endpoints.
    checked = 0
    for extra, fourth, removed, horizon, minima in final:
        minima[181] = 3
        scanned, possible = search(extra, fourth, minima, abundance(horizon), removed)
        checked += scanned
        assert not possible, extra
        scanned, possible = search(extra, fourth, minima, abundance(horizon), removed, fixed_181=True)
        checked += scanned
        assert not possible, extra
    print(f'Checked {checked} final states. Prefix (121, 241, 361) requires at least eight repeated bases.')


if __name__ == '__main__':
    main()
