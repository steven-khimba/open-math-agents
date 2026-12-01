"""Exclude repeated fourths and simple fourths forcing at least two new bases.

The optional upper-band replay covers simple fourths forcing one new base.

Uses the established fourth range and the seven-repeat lower bound from
the fourth-component replay for (121,157).
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


KNOWN_REPEATED = frozenset((11, 37, 61, 79, 109, 547))
FIRST_SIMPLES = (157, 1093)
LEAST_FOURTH, GREATEST_FOURTH = 162_601, 325_453
FACTOR_LIMIT = 200_000_000
UNKNOWN_POWER_LIMIT = 20_000_000_000
REPEATED_FOURTHS = (167281, 201601, 212521, 271441, 279841, 323761)


def abundance(value):
    return Fraction(value + 1, value)


def allowed(value):
    return value % 12 == 1 and gcd(value * (value + 1), 1365) == 1


def return_baseline(base):
    """Bound the 109-adic return before amplification by the exponent."""
    if not any(pow(base, exponent, 109) == 108 and allowed(pow(base, exponent, 5460))
               for exponent in range(1, 109)):
        return 0
    valuation = 1
    modulus = 109**2
    while pow(base, 108, modulus) == 1:
        valuation += 1
        modulus *= 109
    return valuation


def minimum_powers(bases, prefix, supply, least, factors, allow_simple):
    """Lower powers in a fixed support, or with one more repeated base."""
    support = bases | set(prefix) | {2}
    for base in sorted(bases - {11}):
        exponent = max(2, supply[base], 3 if base == 37 else 4 if base == 109 else 1)
        value = base**exponent
        while True:
            if value >= least and allowed(value):
                if value > FACTOR_LIMIT:
                    break
                successor = factors(value + 1)
                if (successor.get(11, 0) + supply[11] <= 2
                        and all(successor.get(p, 0) + supply[p] <= 1 for p in prefix)):
                    extra = successor.keys() - support
                    if len(extra) <= 1 and (not allow_simple or all(
                            p >= least and successor[p] == 1 and allowed(p) for p in extra)):
                        break
            value *= base
            exponent += 1
        yield base, value, exponent


def verify(primes_below, factor_counts, forest_interval, could_be_prime, target):
    trial_primes = (2, *primes_below(isqrt(FACTOR_LIMIT + 1) + 1))
    trial_unknown = primes_below(isqrt(UNKNOWN_POWER_LIMIT) + 1)

    @cache
    def factors(value):
        assert value <= FACTOR_LIMIT + 1
        result = {}
        for prime in trial_primes:
            if prime * prime > value:
                break
            while value % prime == 0:
                result[prime] = result.get(prime, 0) + 1
                value //= prime
        if value > 1:
            result[value] = 1
        return result

    baseline = cache(return_baseline)
    open_eight, open_nine, fixed_nine = [], [], []
    checked = 0

    # 79 can supply 109 only in a phase forcing a repeat at 3121.
    assert factor_counts(79**2 + 1) == {2: 1, 3121: 1} and (3121 + 1) % 7 == 0
    assert all(e % 4 == 2 for e in range(108) if pow(79, e, 109) == 108)
    for fourth in primes_below(GREATEST_FOURTH + 1):
        if fourth < LEAST_FOURTH or not allowed(fourth):
            continue
        prefix = (*FIRST_SIMPLES, fourth)
        successor = factors(fourth + 1)
        extras = successor.keys() - KNOWN_REPEATED - set(prefix) - {2}
        if len(extras) == 3:
            fixed_nine.append((121, *prefix))
        if len(extras) != 2:
            continue

        checked += 1
        supply = Counter({37: 1, 109: 1, 61: 1, 79: 1, 547: 1})
        supply.update(successor)
        if supply[11] > 2 or any(supply[p] > 1 for p in prefix):
            continue
        bases = KNOWN_REPEATED | extras
        after = target / prod(abundance(w) for w in prefix)
        if after <= 1:
            continue
        least = max(fourth + 1, int(1 / (after - 1)) + 1)

        # Eight repeats and three fixed simples force twelve cost-one
        # vertices. Exactly one further simple prime can remain.
        powers = tuple(minimum_powers(bases, prefix, supply, least, factors, allow_simple=True))
        exponent_109 = next(e for p, _, e in powers if p == 109)
        debt = exponent_109 - supply[109]
        support = bases | set(prefix)
        for base in bases - {11, 109}:
            if base == 79 and 3121 not in bases:
                continue
            initial = baseline(base)
            if initial:
                # A copy above the baseline forces a primitive prime
                # congruent to 1 modulo 109. Include the optional simple
                # as a possible slot even if it is needed for supply.
                slots = 1 + sum(p != base and p % 109 == 1 for p in support)
                debt -= initial + slots
        simple_floor = max(least, 2 * 109**debt - 1) if debt > 0 else least
        upper = prod(abundance(w) for _, w, _ in powers)
        if upper * abundance(simple_floor) >= after:
            _, possible = forest_interval(tuple(sorted(bases)), target / upper, target, 4, set(),
                                         lambda z: z >= simple_floor and allowed(z) and could_be_prime(z),
                                         simple_prefix=prefix)
            if possible:
                open_eight.append((121, *prefix))

        # With nine repeats all three simple vertices are already fixed.
        # The unknown repeat's successor must be smooth over this support.
        powers = minimum_powers(bases, prefix, supply, least, factors, allow_simple=False)
        ratio = after / prod(abundance(w) for _, w, _ in powers)
        if ratio <= 1:
            open_nine.append((121, *prefix))
            continue
        greatest = int(1 / (ratio - 1))
        if greatest > UNKNOWN_POWER_LIMIT:
            open_nine.append((121, *prefix))
            continue
        support |= {2}
        possible = False
        for base in trial_unknown:
            if base * base > greatest:
                break
            if base in support:
                continue
            power = base * base
            while power < least:
                power *= base
            while power <= greatest:
                if allowed(power):
                    remainder = power + 1
                    for prime in support:
                        while remainder % prime == 0:
                            remainder //= prime
                    if remainder == 1:
                        possible = True
                        break
                power *= base
            if possible:
                break
        if possible:
            open_nine.append((121, *prefix))

    print(f"Checked {checked} fourths with two new bases.")
    return open_eight, open_nine, fixed_nine


def verify_ninth_for_repeated_fourth(residual, factor_counts, could_be_prime):
    """Exactly eight repeats fail when the fourth component is 409 squared."""
    assert 167281 == 409**2 and factor_counts(167282) == {2: 1, 83641: 1}
    support = (*sorted(KNOWN_REPEATED), 409, 83641)
    residual['verify_extra_successors'](factor_counts)
    avoids_reserved = residual['avoids_reserved']
    targets = {
        61: (31, 1861, 6922921, 17),
        79: (5, 3121, 41, 17, 1021793),
        547: (137, 5, 41, 17),
        83641: (13, 181),
    }
    for base, factors in targets.items():
        for valuation, prime in enumerate(factors):
            assert factor_counts(prime) == {prime: 1}
            assert prime not in support and pow(base, 1 << valuation, prime) == prime - 1
            assert (prime < 167281 and prime not in FIRST_SIMPLES) or not avoids_reserved(prime) or prime == 6922921
    assert factor_counts(93553) == {93553: 1}
    assert 93553 < 167281 and 93553 not in support and (6922921 + 1) % 93553 == 0

    for base, step in ((37, 1), (61, 1), (79, 32), (547, 1), (83641, 1)):
        assert not any(pow(base, exponent, 109) == 108
                       and avoids_reserved(pow(base, exponent, 1365))
                       for exponent in range(0, lcm(step, 108), step))
    assert all((value + 1) % 109 for value in (121, 167281, *FIRST_SIMPLES))

    # At exactly eight repeats, the R=409² and 11² vertices are fixed.
    # Exponent 109 is at least 32. The 31 remaining returns must come
    # from at most two later simples, so one is at least 2·109^16−1.
    # Remove it and any simple ancestors, leaving the two fixed primes.
    target = residual['TARGET'] / (abundance(121) * abundance(167281))
    repeated = (37**16, 61**16, 79**32, 109**32, 547**16, 83641**4)
    upper = prod(abundance(w) for w in repeated)
    horizon = 2 * 109**16 - 1

    def allowed_simple(p):
        return p > 167281 and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

    total = 0
    for removed in (1, 2):
        loss = abundance(horizon)**removed
        count, possible = residual['forest_interval'](tuple(sorted(support)), target / (upper * loss), target,
                                                     4 - removed, set(), allowed_simple,
                                                     simple_prefix=FIRST_SIMPLES)
        total += count
        assert not possible, removed
    print(f"Fourth 167281 requires at least nine repeated bases ({total} forest states).")


def verify_repeated_fourths(directory, residual, prime_gaps, factor_counts, prefix, could_be_prime):
    primes_below = prime_gaps['primes_below']
    candidates = []
    for prime in primes_below(isqrt(GREATEST_FOURTH) + 1):
        value = prime * prime
        while value <= GREATEST_FOURTH:
            if value >= LEAST_FOURTH and gcd(value * (value + 1), 1365) == 1:
                candidates.append((121, *FIRST_SIMPLES, value))
            value *= prime
    assert len(candidates) == 13
    survivors = prefix['verify_prefixes'](sorted(candidates), residual, primes_below, factor_counts, 1_500_000,
                                          require_strong=True, minimum_repeated=7)
    assert tuple(start[-1] for start in survivors) == REPEATED_FOURTHS
    run_path(str(directory / 'erdos1052-residual-4033-eighth-1093.py'), run_name='__main__')
    exclusions = list(survivors)
    first = exclusions.pop(0)
    assert not prefix['verify_prefixes'](exclusions, residual, primes_below, factor_counts, 1_500_000,
                                         segment_limit=200_000_000, factor_limit=500_000_000_000,
                                         require_strong=True, minimum_repeated=8)
    verify_ninth_for_repeated_fourth(residual, factor_counts, could_be_prime)
    assert not prefix['verify_prefixes']([first], residual, primes_below, factor_counts, 1_500_000,
                                         segment_limit=200_000_000, factor_limit=500_000_000_000,
                                         require_strong=True, minimum_repeated=9)


def verify_upper_band(residual, prefix, primes_below, factor_counts, lower_bound):
    known_bases = KNOWN_REPEATED | {2, *FIRST_SIMPLES}
    starts = [
        (121, *FIRST_SIMPLES, fourth)
        for fourth in primes_below(GREATEST_FOURTH + 1)
        if fourth >= lower_bound and allowed(fourth)
        and len(set(factor_counts(fourth + 1)) - known_bases) == 1
    ]
    for offset in range(0, len(starts), 64):
        survivors = prefix['verify_prefixes'](
            starts[offset:offset + 64], residual, primes_below, factor_counts, 400_000,
            segment_limit=200_000_000, factor_limit=500_000_000_000,
            require_strong=True, minimum_repeated=8,
        )
        assert not survivors, survivors
    print(f'Excluded {len(starts)} simple fourths from {lower_bound} through {GREATEST_FOURTH}.')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--upper-band', type=int, metavar='LOWER_BOUND',
                        help='also replay simple fourths at or above this bound')
    args = parser.parse_args()
    if args.upper_band is not None and not LEAST_FOURTH <= args.upper_band <= GREATEST_FOURTH:
        parser.error(f'--upper-band must be in [{LEAST_FOURTH}, {GREATEST_FOURTH}]')
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    prefix = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    primes_below, factor_counts = gaps['primes_below'], binary['factor_counts']
    target = residual['TARGET'] / abundance(121)
    open_eight, open_nine, fixed_nine = verify(primes_below, factor_counts, residual['forest_interval'],
                                               pure['could_be_prime'], target)
    assert len(open_eight) == 1 and len(open_nine) == 9 and len(fixed_nine) == 96
    prefix['verify_strong_connectivity'](residual)
    exceptional = sorted(set(open_eight + open_nine))
    assert not prefix['verify_prefixes'](exceptional, residual, primes_below, factor_counts, 1_500_000,
                                         require_strong=True, minimum_repeated=7)
    assert not prefix['verify_prefixes'](fixed_nine, residual, primes_below, factor_counts, 400_000,
                                         segment_limit=500_000, factor_limit=FACTOR_LIMIT,
                                         require_strong=True, minimum_repeated=9)
    verify_repeated_fourths(directory, residual, gaps, factor_counts, prefix, pure['could_be_prime'])
    if args.upper_band is not None:
        verify_upper_band(residual, prefix, primes_below, factor_counts, args.upper_band)


if __name__ == '__main__':
    main()
