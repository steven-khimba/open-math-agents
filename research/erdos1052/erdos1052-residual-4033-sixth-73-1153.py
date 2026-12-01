"""Verify six repeats after (73,1153) and optionally replay its exclusion."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 1153)
FIXED = (37, 109, 577)
SMALL_BASE_LIMIT = 2500
SECOND_BASE_LIMITS = (5000, 20_000, 50_000, 100_000)
COARSE_POWER_LIMIT = 10**9
SUCCESSOR_FACTOR_LIMIT = 10**12
EXACT_ABUNDANCE_LIMIT = 10**25


def abundance(value):
    return Fraction(value + 1, value)


def verify(repo, *, replay=False):
    directory = repo / 'research' / 'erdos1052'
    if not directory.is_dir():
        directory = repo
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    fifth = run_path(str(directory / 'erdos1052-residual-4033-fifth-73.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    forest = residual['forest_interval']
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    target, cost = residual['TARGET'], residual['COST']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    second = PREFIX[-1]
    small_primes = tuple(primes_below(second))
    trial_primes = (2, *primes_below(isqrt(SUCCESSOR_FACTOR_LIMIT + 1) + 1))
    simple_cost = cost - 5
    outside_prefix = simple_cost - len(PREFIX)

    assert cost == 12 and set(residual['BASES']) == {37, 109}
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(second) == {second: 1} and factor_counts(second + 1) == {2: 1, 577: 1}
    assert 73 < 577 < second
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)

    @cache
    def admissible(value):
        return gcd(value * (value + 1), modulus) == 1

    @cache
    def viable_simple(value):
        return value > second and value % 3 == 1 and admissible(value)

    @cache
    def allowed(value):
        return viable_simple(value) and pure['could_be_prime'](value)

    def search(bases, lower, upper, budget, required=()):
        return forest(tuple(sorted(bases)), lower, upper, budget, set(required), allowed, PREFIX)

    assert factor_counts(578) == {2: 1, 17: 2} and 17 < 73
    assert (577**2 + 1) % 5 == 0
    assert factor_counts(577**4 + 1) == {2: 1, 41: 1, 1351728281: 1}
    assert 41 < 73 and 1351728281 % 3 == 2
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1} and 1721441 % 3 == 2
    assert factor_counts(41**2 + 1) == {2: 1, 29: 2} and 29 < 73
    assert factor_counts(41**4 + 1) == {2: 1, 137: 1, 10313: 1} and 73 < 137 < second
    assert pow(41, 8, 17) == 16 and 17 < 73
    assert factor_counts(11**2 + 1) == {2: 1, 61: 1} and 61 < 73
    assert factor_counts(11**4 + 1) == {2: 1, 7321: 1} and (7321 + 1) % 7 == 0
    assert pow(11, 8, 17) == 16
    assert 383 % 3 == 2 and (383**2 + 1) % 5 == 0
    assert pow(383, 4, 17) == 16 and pow(383, 4, 41) == 40

    # The prefix forces three repeats. With only these bases the low classes
    # at 37, 109 and 577 would require additional repeated successors.
    large_fixed = (37**16, 109**32, 577**8)
    large_upper = prod(map(abundance, large_fixed))
    checked, possible = search(FIXED, target / large_upper, target, cost - len(FIXED))
    assert not possible
    print(f'Exactly three repeats excluded in {checked:,} states.', flush=True)
    fifth['verify']((second,))

    # For an exactly-five support, v2(e577)=2 would fix both remaining bases.
    # The forced successor classes at 41 then require e41>=16. The absent
    # 1721441 prevents the low class at 109 despite the presence of 41.
    bases = (*FIXED, 41, 1351728281)
    minima = (37**16, 109**32, 577**4, 41**16, 1351728281**2)
    checked, possible = search(bases, target / prod(map(abundance, minima)), target, simple_cost)
    assert not possible
    print(f'v2(e577)=2 excluded in {checked:,} states.', flush=True)

    # Remove simple suppliers of either unseen base and their simple
    # ancestors. Each removed value is at least twice the base cutoff minus
    # one. Neither of the two known terminal components is removed.
    checked = 0
    for removed in range(outside_prefix + 1):
        loss = abundance(SMALL_BASE_LIMIT**2)**2 * abundance(2 * SMALL_BASE_LIMIT - 1)**removed
        n, possible = search(FIXED, target / (large_upper * loss), target, simple_cost - removed)
        checked += n
        assert not possible
    print(f'A variable base is below {SMALL_BASE_LIMIT:,} ({checked:,} states).', flush=True)

    def least_admissible(base, exponent):
        value = base**exponent
        while value <= second or not admissible(value):
            value *= base
        return value

    def tiers():
        unbounded = set(primes_below(SMALL_BASE_LIMIT)) - set(FIXED) - set(PREFIX) - reserved
        bounds = {}
        for cutoff in SECOND_BASE_LIMITS:
            scanned = 0
            for small in sorted(unbounded):
                # The larger unseen base is at least cutoff and cannot
                # supply the listed small forced destinations by itself.
                e37 = 3 if small == 19 else 4 if small == 89 and cutoff <= 10529 else 8 if small == 17 else 16
                e109 = 4 if small == 41 else 16 if small == 1601 else 32
                e577 = 3 if small == 17 else 8
                small_floor = {
                    11: 4 if cutoff <= 7321 else 16,
                    41: 16,
                    383: 8,
                }.get(small, 2)
                minima = (37**e37, 109**e109, 577**e577,
                          least_admissible(small, small_floor), cutoff**2)
                upper = prod(map(abundance, minima))
                for removed in range(outside_prefix + 1):
                    loss = abundance(2 * cutoff - 1)**removed
                    n, possible = search((*FIXED, small), target / (upper * loss), target, simple_cost - removed)
                    scanned += n
                    if possible:
                        break
                else:
                    bounds[small] = cutoff
            unbounded -= bounds.keys()
            print(f'Cutoff {cutoff:,}: {scanned:,} states, {len(unbounded)} smaller bases need a larger cutoff.', flush=True)
        assert not unbounded, sorted(unbounded)
        primes = tuple(primes_below(max(bounds.values())))
        available = set(primes) - set(FIXED) - set(PREFIX) - reserved
        return [(smaller, larger) for smaller, cutoff in sorted(bounds.items())
                for larger in primes if smaller < larger < cutoff and larger in available]

    @cache
    def coarse_powers(base, exponent):
        """Keep exact small successor obstructions and overestimate the last band."""
        value = base**exponent
        powers = []
        while value <= COARSE_POWER_LIMIT:
            if value > second and admissible(value):
                obstructing = frozenset(q for q in factor_counts(value + 1)
                                        if q not in (*PREFIX, 2) and not viable_simple(q))
                powers.append((value, obstructing))
            value *= base
        while not admissible(value):
            value *= base
        powers.append((value, frozenset()))
        return tuple(powers)

    @cache
    def factors_within_cap(value):
        assert value <= SUCCESSOR_FACTOR_LIMIT + 1
        result = Counter()
        for prime in trial_primes:
            if prime * prime > value:
                break
            while value % prime == 0:
                value //= prime
                result[prime] += 1
        if value > 1:
            result[value] += 1
        return result

    @cache
    def can_supply_109(base):
        return any(pow(base, e, 109) == 108 and gcd(pow(base, e, modulus) + 1, modulus) == 1
                   for e in range(108))

    assert not any(can_supply_109(base) for base in FIXED)
    assert all(factor_counts(p) == {p: 1} and pow(577, 16, p) == p - 1
               and not viable_simple(p) for p in (449, 641, 1249))
    assert factor_counts(17**4 + 1) == {2: 1, 41761: 1} and (41761 + 1) % 7 == 0

    def exponent_options(base, floor, claims_109, support):
        exponent, value = 0, floor
        while value > 1:
            assert value % base == 0
            value //= base
            exponent += 1
        phase = 1
        if base == 37 and 19 not in support:
            phase = 4 if {89, 10529} <= support else 8 if 17 in support else 16
        elif base == 109:
            phase = 8 if {17, 97} <= support else 16 if 1601 in support else 32
        elif base == 17:
            phase = 4 if 41761 in support else 8
        elif base == 11:
            phase = 2 if 61 in support else 4 if 7321 in support else 8

        def arithmetic(e):
            if e % phase:
                return False
            if base == 577 and (e % 8 in (2, 4, 6) or e % 32 == 16 or e % 2 and 17 not in support):
                return False
            if base not in FIXED and (pow(base, e, 109) == 108) != claims_109:
                return False
            return gcd(pow(base, e, modulus) + 1, modulus) == 1

        value = floor
        while value <= EXACT_ABUNDANCE_LIMIT:
            if arithmetic(exponent) and not any(q not in support and q not in PREFIX
                                                and pow(base, exponent, q) == q - 1 for q in small_primes):
                yield value, exponent, True
            value *= base
            exponent += 1
        # All remaining tests are periodic. In the open band only the
        # abundance at the first qualifying exponent bounds larger powers.
        for _ in range(lcm(*(p - 1 for p in (*reserved, 109)), phase, 32)):
            if arithmetic(exponent):
                yield value, exponent, False
                return
            value *= base
            exponent += 1

    pairs = tiers()
    checked = 0
    survivors = []
    for smaller, larger in pairs:
        bases = (*FIXED, smaller, larger)
        support = set(bases)
        e37 = 3 if 19 in support else 4 if {89, 10529} <= support else 8 if 17 in support else 16
        # The class v2(e109)=2 forces 1721441, beyond every established tier.
        e109 = 8 if {17, 97} <= support else 16 if 1601 in support else 32
        e577 = 3 if 17 in support else 8
        minima = tuple(next(value for value, bad in coarse_powers(q, e) if bad <= support)
                       for q, e in zip(bases, (e37, e109, e577, 2, 2)))
        n, possible = search(support, target / prod(map(abundance, minima)), target, simple_cost)
        checked += n
        if possible:
            survivors.append((bases, minima))
    print(f'{len(pairs):,} supports, {checked:,} coarse states, {len(survivors)} require refinement.', flush=True)

    checked = 0
    for bases, minima in survivors:
        support = set(bases)
        donor_choices = [(False, True) if q not in FIXED and can_supply_109(q) else (False,) for q in bases]
        for donors in product(*donor_choices):
            options = (exponent_options(q, value, claim, support) for q, value, claim in zip(bases, minima, donors))
            for band in product(*options):
                lower = target / prod(abundance(value) for value, _, _ in band)
                upper = target / prod(abundance(value) for value, _, exact in band if exact)
                budget = cost - sum(residual['twos'](value + 1) if exact else 1 for value, _, exact in band)
                required = Counter()
                for value, _, exact in band:
                    if exact and value <= SUCCESSOR_FACTOR_LIMIT:
                        required.update({q: e for q, e in factors_within_cap(value + 1).items()
                                         if q != 2 and q not in support})
                if any(e != 1 or q not in PREFIX and not allowed(q) for q, e in required.items()):
                    continue

                if any(donors):
                    cuts = ((0, None),)
                else:
                    # No repeated base or prefix prime supplies 109. Of the
                    # at most five other simple suppliers one must provide
                    # at least this many copies beyond the transfer seed.
                    exponent_109 = band[bases.index(109)][1]
                    copies = (exponent_109 - 1 + outside_prefix - 1) // outside_prefix
                    threshold = 2 * 109**copies - 1
                    cuts = ((d, threshold) for d in range(1, outside_prefix + 1))
                for count, threshold in cuts:
                    keep = set(required) if threshold is None else {q for q in required if q < threshold}
                    loss = Fraction(1) if threshold is None else abundance(threshold)**count
                    n, possible = search(support, lower / loss, upper, budget - count, keep)
                    checked += n
                    assert not possible, (bases, band, donors, count)
    print(f'All refined supports excluded in {checked:,} states. At least six repeats are required.', flush=True)
    if replay:
        prefix_replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
        prefix_replay['verify_strong_connectivity'](residual)
        print('Segmented replay with a 700,000,000 search cap and a 1,000,000,000,000 factorisation cap.',
              flush=True)
        prefix_replay['verify_prefixes']([PREFIX], residual, primes_below, factor_counts, 1_500_000,
                                         segment_limit=700_000_000, factor_limit=1_000_000_000_000,
                                         require_strong=True, minimum_repeated=6)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python -O so the certificate assertions are checked.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('repository', nargs='?', default=Path(__file__).resolve().parent, type=Path,
                        help='repository root or its research/erdos1052 directory')
    parser.add_argument('--replay', action='store_true', help='run the bounded segmented search after the proof')
    args = parser.parse_args()
    verify(args.repository.resolve(), replay=args.replay)
