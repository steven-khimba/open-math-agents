"""Verify six repeats after (73,1033) and optionally replay its exclusion."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 1033)
FIXED = (11, 37, 47, 109)
BASE_LIMIT = 200_000
COARSE_POWER_LIMIT = 10**9
SUCCESSOR_FACTOR_LIMIT = 10**12
EXACT_ABUNDANCE_LIMIT = 10**25


def abundance(value):
    return Fraction(value + 1, value)


def retained_frontier(bases, lower, upper, cost, allowed, residual):
    """List the first points reaching the interval, with their unused cost.

    A point with unused cost can have further simple vertices. The caller
    checks that every point in the one-deletion replay uses the whole budget.
    """
    prefix_cost = sum(residual['twos'](prime + 1) for prime in PREFIX)
    stack = [(PREFIX[-1], prod(map(abundance, PREFIX)), PREFIX, cost - prefix_cost)]
    frontier = []
    visited = 0
    while stack:
        last, current, roots, left = stack.pop()
        visited += 1
        if current >= lower:
            if current <= upper:
                frontier.append((current, left))
            continue
        if not left:
            continue
        # The next prime must be large enough for its factor to stay below
        # upper. The remaining factors also need enough room to reach lower.
        threshold = current / (upper - current)
        cutoff = max(last, (threshold.numerator - 1) // threshold.denominator)
        horizon = int(Fraction(2 * (len(roots) + left)) / (1 - current / lower)) + 1
        if horizon <= cutoff:
            continue

        for size in range(len(roots) + 1):
            for children in combinations(roots, size):
                odd_children = prod(children)
                for cost_next in range(1, left + 1):
                    step = odd_children << cost_next
                    limit = (horizon + 1) // step
                    if limit * step <= cutoff + 1:
                        continue
                    for part in residual['smooth_parts'](limit, bases):
                        prime = step * part - 1
                        if prime <= cutoff or prime in bases or not allowed(prime):
                            continue
                        larger = current * abundance(prime)
                        if larger <= upper:
                            remaining = tuple(p for p in roots if p not in children) + (prime,)
                            stack.append((prime, larger, remaining, left - cost_next))
    return visited, frontier


def verify(repo, *, replay=False):
    directory = repo / 'research' / 'erdos1052'
    if not directory.is_dir():
        directory = repo
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    fifth = run_path(str(directory / 'erdos1052-residual-4033-fifth-73.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    factor_counts = binary['factor_counts']
    primes_below = gaps['primes_below']
    target, total_cost = residual['TARGET'], residual['COST']
    reserved = residual['RESERVED']
    modulus = prod(reserved)
    forest = residual['forest_interval']
    twos = residual['twos']
    second = PREFIX[-1]
    simple_cost = total_cost - 5
    free_simples = simple_cost - sum(twos(p + 1) for p in PREFIX)

    @cache
    def admissible(w):
        return gcd(w * (w + 1), modulus) == 1

    @cache
    def simple(p):
        return p > second and p % 3 == 1 and admissible(p)

    @cache
    def allowed(p):
        return simple(p) and pure['could_be_prime'](p)

    def search(support, low, high, cost, required=()):
        return forest(tuple(sorted(support)), low, high, cost, set(required), allowed, PREFIX)

    assert total_cost == 12 and free_simples == 5 and set(residual['BASES']) == {37, 109}
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    assert factor_counts(73) == {73: 1} and factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(second) == {second: 1} and factor_counts(second + 1) == {2: 1, 11: 1, 47: 1}
    assert 11 < 73 and 47 < 73
    fifth['verify']((second,))
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)

    # If e has two-adic valuation s, the odd prime divisors of p^(2^s)+1
    # divide p^e+1. A non-simple prime outside the prefix must be repeated.
    phases = {
        11: ((0, {3}), (1, {61}), (2, {7321}), (3, {17, 6304673})),
        37: ((0, {19}), (1, {5}), (2, {89, 10529}), (3, {17})),
        47: ((0, {3}), (1, {5}), (2, {97}), (3, {11905643330881})),
        109: ((0, {5}), (1, {13}), (2, {41, 1721441}), (3, {17, 97}), (4, {1601})),
    }
    for p, phase in phases.items():
        for s, required in phase:
            for q in required:
                assert factor_counts(q) == {q: 1}
                assert q not in PREFIX and not simple(q)
                assert pow(p, 1 << s, q) == q - 1

    def forced_floor(base, allowed_support):
        return next((1 << s for s, required in phases.get(base, ()) if required <= allowed_support),
                    2**len(phases[base]) if base in phases else 2)

    def least(base, exponent):
        w = base**exponent
        while w <= second or not admissible(w):
            w *= base
        return w

    def phase_ok(base, e, support):
        s = twos(e)
        return all(s != j or required <= support for j, required in phases.get(base, ()))

    def exponent_period(base):
        return 2 ** len(phases.get(base, ()))

    @cache
    def coarse(base, start):
        w, e = base**start, start
        options = []
        while w <= COARSE_POWER_LIMIT:
            if w > second and admissible(w):
                bad = frozenset(q for q in factor_counts(w + 1) if q not in (*PREFIX, 2) and not simple(q))
                options.append((w, e, bad))
            w *= base
            e += 1
        while not admissible(w):
            w *= base
            e += 1
        options.append((w, e, frozenset()))
        return options

    def coarse_floor(base, support):
        start = forced_floor(base, support)
        for w, e, bad in coarse(base, start):
            if w > COARSE_POWER_LIMIT or bad <= support and phase_ok(base, e, support):
                return w, e
        raise AssertionError('The open band must cover all larger powers.')

    # Delete the unknown repeat and all its simple suppliers and ancestors.
    # Each deleted simple prime is at least twice the base cutoff minus one.
    # The two known prefix primes cannot be deleted. At a base this large,
    # the only lower phase still possible at a fixed repeat is e47=8 mod16.
    large_support = set(FIXED) | {11905643330881}
    for cases in phases.values():
        for _, required in cases:
            assert not required & set(FIXED)
            if len(required) == 1 and min(required) >= BASE_LIMIT:
                assert required <= large_support
    repeated_upper = abundance(BASE_LIMIT**2) * prod(
        abundance(least(p, forced_floor(p, large_support))) for p in FIXED
    )
    interval_count = 0
    for deleted in range(free_simples + 1):
        lower = target / (repeated_upper * abundance(2 * BASE_LIMIT - 1)**deleted)
        budget = simple_cost - deleted
        if deleted != 1:
            n, possible = search(FIXED, lower, target, budget)
            interval_count += n
            assert not possible, deleted
            continue

        n, frontier = retained_frontier(FIXED, lower, target, budget, allowed, residual)
        interval_count += n
        assert frontier == [
            (Fraction(1100683272128, 1083756237037), 0),
            (Fraction(682134630848, 671643035677), 0),
        ]

    # Exactly one deleted simple vertex consumes the whole unused cost.
    # It must itself supply the new repeated base and has two-adic cost one.
    suppliers = []
    for retained, _ in frontier:
        ratio = target / retained
        low = int(1 / (ratio - 1)) + 1
        high = int(1 / (ratio / repeated_upper - 1))
        for prime in range(low, high + 1):
            if prime % 4 == 1 and allowed(prime) and factor_counts(prime) == {prime: 1}:
                suppliers.extend((prime, q, copies) for q, copies in factor_counts(prime + 1).items()
                                 if q >= BASE_LIMIT)
    assert suppliers == [(3030217, 1515109, 1)]
    prime, q, copies = suppliers[0]
    # Each fixed repeated exponent is divisible by 16 for this support.
    # Since 32 does not divide q-1, none of those powers can be -1 mod q.
    # The lone simple supplier contributes only one copy, and q must repeat.
    assert all(forced_floor(p, set(FIXED) | {q}) % 16 == 0 for p in FIXED)
    assert (q - 1) % 32 != 0 and copies == 1
    assert all(value % q != 0 for value in (residual['TRANSFER'], *(p + 1 for p in PREFIX)))
    print(f'The fifth repeated base is below {BASE_LIMIT:,} ({interval_count:,} forest states).', flush=True)

    survivors = []
    support_count = states = 0
    for q in primes_below(BASE_LIMIT):
        if q in (*FIXED, *PREFIX) or q in reserved:
            continue
        bases = (*FIXED, q)
        mins = tuple(coarse_floor(p, set(bases)) for p in bases)
        n, possible = search(bases, target / prod(abundance(w) for w, _ in mins), target, simple_cost)
        states += n
        support_count += 1
        if possible:
            survivors.append((bases, mins))
    print(f'{support_count:,} supports, {states:,} coarse states, {len(survivors)} require refinement.', flush=True)

    trial_primes = (2, *primes_below(isqrt(SUCCESSOR_FACTOR_LIMIT + 1) + 1))
    small_primes = tuple(primes_below(second))

    @cache
    def factor_small(w):
        assert w <= SUCCESSOR_FACTOR_LIMIT + 1
        result = Counter()
        for q in trial_primes:
            if q * q > w:
                break
            while w % q == 0:
                w //= q
                result[q] += 1
        if w > 1:
            result[w] += 1
        return result

    # The reserved-prime periods all divide 108, as does the period at 109.
    assert all(108 % (p - 1) == 0 for p in reserved)

    def can_supply_109(base):
        return any(pow(base, e, 109) == 108 and gcd(pow(base, e, modulus) + 1, modulus) == 1
                   for e in range(108))

    assert not any(can_supply_109(p) for p in FIXED)

    def bands(p, lower, support, claims_109):
        w, e = lower

        def modular(e):
            return phase_ok(p, e, support) and gcd(pow(p, e, modulus) + 1, modulus) == 1 and (
                p in FIXED or (pow(p, e, 109) == 108) == claims_109)

        while w <= EXACT_ABUNDANCE_LIMIT:
            if modular(e) and not any(q not in support and q not in PREFIX
                                      and pow(p, e, q) == q - 1 for q in small_primes):
                yield w, e, True
            w *= p
            e += 1
        # All remaining tests are periodic. In the open band the first
        # qualifying exponent bounds both abundance and supplier demand.
        for _ in range(lcm(exponent_period(p), 108, *(q-1 for q in reserved))):
            if modular(e):
                yield w, e, False
                break
            w *= p
            e += 1

    states = 0
    for bases, mins in survivors:
        q = bases[-1]
        support = set(bases)
        for donor in (False, True) if can_supply_109(q) else (False,):
            for band in product(*(bands(p, w, support, donor) for p, w in zip(bases, mins))):
                lower = target / prod(abundance(w) for w, _, _ in band)
                upper = target / prod(abundance(w) for w, _, exact in band if exact)
                budget = total_cost - sum(twos(w + 1) if exact else 1 for w, _, exact in band)
                required = Counter()
                for w, _, exact in band:
                    if exact and w <= SUCCESSOR_FACTOR_LIMIT:
                        required.update({p: e for p, e in factor_small(w + 1).items()
                                         if p != 2 and p not in support})
                if any(e != 1 or p not in PREFIX and not allowed(p) for p, e in required.items()):
                    continue
                # The prefix supplies no 109, and the transfer supplies one
                # copy. With no repeated donor, a simple supplier needs this many.
                e109 = band[bases.index(109)][1]
                copies = (e109 - 1 + free_simples - 1) // free_simples
                threshold = 2 * 109**copies - 1
                cases = ((0, None),) if donor else ((n, threshold) for n in range(1, free_simples + 1))
                for removed, cut in cases:
                    keep = set(required) if cut is None else {p for p in required if p < cut}
                    loss = 1 if cut is None else abundance(cut)**removed
                    n, possible = search(bases, lower / loss, upper, budget - removed, keep)
                    states += n
                    assert not possible, (bases, band, donor, removed)
    print(f'All refined supports excluded in {states:,} states. At least six repeats are required.', flush=True)

    if replay:
        prefix_replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
        prefix_replay['verify_strong_connectivity'](residual)
        print('Segmented replay with a 300,000,000 search cap and a 1,000,000,000,000 factorisation cap.',
              flush=True)
        prefix_replay['verify_prefixes']([PREFIX], residual, primes_below, factor_counts, 1_500_000,
                                         segment_limit=300_000_000, factor_limit=1_000_000_000_000,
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
