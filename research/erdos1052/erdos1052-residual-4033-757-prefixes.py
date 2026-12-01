"""Eliminate high-component prefixes with two unforced slots after 73."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def allowed(value):
    return value % 4 == 1 and gcd(value * (value + 1), 1365) == 1


def least_power(base, exponent, cutoff, unit_cost=True):
    value = base**exponent
    while (value < cutoff or gcd(value * (value + 1), 1365) != 1
           or (unit_cost and value % 4 != 1)):
        value *= base
    return value


def valuation(value, prime):
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def optional_interval(target, repeat_cap, first):
    upper = target / abundance(first)
    lower = upper / repeat_cap
    if upper <= 1:
        return 1, 0
    if lower <= 1:
        return first + 1, None
    return max(first + 1, (1 / (upper - 1)).__ceil__()), (1 / (lower - 1)).__floor__()


def smooth_successors(smooth_parts, minimum, maximum, support):
    return (2 * part - 1 for part in smooth_parts((maximum + 1) // 2, tuple(sorted(support)))
            if 2 * part - 1 >= minimum and allowed(2 * part - 1))


def upper_baseline(base_cap):
    roots, modulus = list(range(1, 109)), 109
    for level in range(1, 8):
        lifted = 109 * modulus
        roots = [r + i * modulus for r in roots for i in range(109)
                 if pow(r + i * modulus, 108, lifted) == 1]
        modulus = lifted
        if modulus > base_cap and [r for r in roots if r <= base_cap] == [1]:
            return level
    raise AssertionError(f'No baseline bound established up to {base_cap}')


def verify_two_slot_prefix(prefix, residual, factor_counts, primes_below, could_be_prime):
    incoming = Counter({37: 1, 109: 1})
    used = {}
    for component in prefix:
        [(base, exponent)] = factor_counts(component).items()
        assert base not in used
        used[base] = exponent
        factors = factor_counts(component + 1).copy()
        assert factors.pop(2) == 1
        incoming.update(factors)
    for base, exponent in used.items():
        assert incoming.pop(base, 0) <= exponent
    used_bases = set(used)
    assert {37, 109} <= incoming.keys() and max(incoming) < prefix[-1]
    assert residual['COST'] - len(prefix) == len(incoming) + 2
    target = residual['TARGET'] / prod(map(abundance, prefix))
    low = (1 / (target - 1)).__ceil__()
    known = incoming.keys() | used_bases
    required = {p: max(exponent, {37: 3, 109: 4}.get(p, 2)) for p, exponent in incoming.items()}
    smooth_parts = residual['smooth_parts']

    # Modulo 3 the total component count is even. If there are no optional
    # atoms, the mandatory powers must give enough abundance even when
    # their cost is unrestricted. Otherwise there must be two optional
    # atoms, and all remaining atoms then have cost one.
    assert target.numerator % 3 == ((-1)**len(prefix) * target.denominator) % 3 != 0
    full_support_cap = prod(abundance(least_power(p, e, low, unit_cost=False))
                            for p, e in required.items())
    if full_support_cap >= target:
        minima = []
        for p, exponent in required.items():
            value = least_power(p, exponent, low, unit_cost=False)
            # With no optional atom, every successor must be supported
            # on known bases. Above this cutoff use the abundance cap
            # without a successor check.
            while value < 10**15 and factor_counts(value + 1).keys() - known - {2}:
                value = least_power(p, valuation(value, p) + 1, low, unit_cost=False)
            minima.append(value)
        full_support_cap = prod(map(abundance, minima))
    assert full_support_cap < target, (prefix, 'no optional atoms')

    # Each new successor base requires a distinct slot. Test the lowest
    # admissible powers against the one or two slots their successors fill.
    smallest = {base: least_power(base, exponent, low) for base, exponent in required.items()}
    new_bases = {base: factor_counts(value + 1).keys() - known - {2} for base, value in smallest.items()}
    for base in sorted(required, key=lambda base: -len(new_bases[base])):
        value = smallest[base]
        extras = new_bases[base]
        support = required | {p: 2 if p < low else 1 for p in extras}
        powers = [least_power(p, e, low) for p, e in support.items() if p != base]
        if len(extras) == 1:
            fixed = abundance(value)
            if fixed >= target:
                required[base] = valuation(value, base) + 1
                continue
            _, stop = optional_interval(target, prod(map(abundance, powers)), value)
            if stop is not None:
                # The free atom may precede the fixed compulsory power.
                start = max(low, (1 / (target / fixed - 1)).__ceil__())
                if not any(smooth_successors(smooth_parts, start, stop, support.keys() | used_bases)):
                    required[base] = valuation(value, base) + 1
        elif len(extras) > 2 or (len(extras) == 2 and abundance(value) * prod(map(abundance, powers)) < target):
            required[base] = valuation(value, base) + 1
    if prefix == (73, 841, 1453, 54517, 45244117):
        local = run_path(str(Path(__file__).with_name('erdos1052-residual-4033-841-45244117.py')))
        required.update(local['verify_low_power'](
            prefix, residual, factor_counts, primes_below, could_be_prime,
        ))
    print(f'{prefix} after minimum-power tests: {required}', flush=True)

    repeat_cap = prod(abundance(least_power(p, e, low)) for p, e in required.items())
    relative = target / repeat_cap
    assert relative > 1
    first_cap = (2 * relative / (relative - 1)).__floor__()
    first_simple = [p for p in smooth_successors(smooth_parts, low, first_cap, known) if could_be_prime(p)]
    constants = {2: {41, 1721441}, 3: {17, 97}, 4: {1601}}
    assert used_bases.isdisjoint(set().union(*constants.values()))
    period = lcm(*(p - 1 for p in (*residual['RESERVED'], 109)))
    returners = [p for p in required.keys() - {109} if any(
        pow(p, e, 109) == 108 and allowed(pow(p, e, 4 * 1365)) for e in range(period)
    )]
    fixed_recipients = sum(p % 109 == 1 for p in known)
    baseline = sum(valuation(p**108 - 1, 109) for p in returners)
    seed = 1 + sum(valuation(p + 1, 109) for p in prefix)
    assert all(needed - known for needed in constants.values())

    # Both free components simple. In increasing order the first successor
    # uses only known bases, and the second can also supply the first.
    for first in first_simple:
        start, stop = optional_interval(target, repeat_cap, first)
        assert stop is not None, (prefix, 'unbounded second simple', first)
        for second in smooth_successors(smooth_parts, start, stop, known | {first}):
            if not could_be_prime(second):
                continue
            recipients = fixed_recipients + (first % 109 == 1) + (second % 109 == 1)
            returned = seed + baseline + len(returners) * recipients
            returned += valuation(first + 1, 109) + valuation(second + 1, 109)
            assert returned < 32, (prefix, first, second, returned)

    # First free component repeated. Its successor fixes the second base
    # or the second has a successor smooth over the known support.
    tested = 0
    for base in primes_below(isqrt(first_cap) + 1):
        if base in known or base in residual['RESERVED']:
            continue
        first = least_power(base, 2, low)
        while first <= first_cap:
            if allowed(first):
                tested += 1
                support = known | {base}
                outward = factor_counts(first + 1)
                extra = outward.keys() - support - {2}
                if len(extra) <= 1:
                    start, stop = optional_interval(target, repeat_cap, first)
                    assert stop is not None, (prefix, 'unbounded second after repeat', first)
                    if extra:
                        [last_base] = extra
                        last = least_power(last_base, outward[last_base], start)
                        candidates = []
                        while last <= stop:
                            candidates.append(last)
                            last *= last_base
                    else:
                        candidates = smooth_successors(smooth_parts, start, stop, support)
                    for last in candidates:
                        if not allowed(last):
                            continue
                        bases = factor_counts(last)
                        if len(bases) == 1 and bases.keys().isdisjoint(support):
                            assert factor_counts(last + 1).keys() - support - {2}, (prefix, first, last)
            first *= base

    # First free component simple, last repeated. If its successor does
    # not name the added base, its remaining power cap bounds that base.
    base_cap = max((first_cap + 1)//2, max(isqrt(optional_interval(target, repeat_cap, p)[1])
                                          for p in first_simple))
    simple_limit = 0
    while 2 * 109**(simple_limit + 1) <= first_cap + 1:
        simple_limit += 1
    bound = seed + simple_limit + baseline + len(returners) * (fixed_recipients + 2)
    bound += upper_baseline(base_cap) + fixed_recipients + 1
    assert bound < 32
    for phase, needed in constants.items():
        unknown = needed - known
        if len(unknown) != 1:
            continue
        [forced] = unknown
        assert forced < low
        phases = [e for e in range(period) if pow(forced, e, 109) == 108 and allowed(pow(forced, e, 4 * 1365))]
        recipients = fixed_recipients + (forced % 109 == 1) + 1
        returned = seed + simple_limit + baseline + len(returners) * recipients
        if phases:
            returned += valuation(forced**108 - 1, 109) + recipients
        phase_floor = 2**phase
        while phase_floor < required[109]:
            phase_floor += 2**(phase+1)
        assert returned < phase_floor, (prefix, phase, returned, phase_floor)
    print(f'{prefix}: excluded, {tested} repeated first options and {len(first_simple)} smooth first options.')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true',
                        help='search after (73, 757) using the certified exclusions')
    parser.add_argument('--replay-733', action='store_true',
                        help='search after (73, 733) using the certified exclusion')
    parser.add_argument('--replay-841', action='store_true',
                        help='search after (73, 841) using the large-prefix replay')
    parser.add_argument('--replay-877', action='store_true',
                        help='search after (73, 877) using the certified exclusion')
    parser.add_argument('--replay-997', action='store_true',
                        help='search after (73, 997) using the certified exclusion')
    parser.add_argument('--replay-631', action='store_true',
                        help='search after (73, 631) using the five-base bound')
    args = parser.parse_args()
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    factor_counts = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))['factor_counts']
    primes_below = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))['primes_below']
    could_be_prime = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))['could_be_prime']
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    exclusions = {
        757: frozenset((73, 757, 1753, fourth) for fourth in (232597, 232633, 232753, 232801, 233173)),
        733: frozenset((73, 733, 1933, 70501, fifth) for fifth in (109528213, 136522993)),
        841: frozenset(((73, 841, 1453, 54517, 45244117),)),
        877: frozenset(((73, 877, 1381, 32041, 28100833),)),
    }
    for certified in exclusions.values():
        for prefix in sorted(certified):
            verify_two_slot_prefix(prefix, residual, factor_counts, primes_below, could_be_prime)
    for second, enabled, segment_limit, factor_limit in (
        (631, args.replay_631, 100_000_000, 1_000_000_000_000),
        (757, args.replay, 300_000_000, 1_000_000_000_000),
        (733, args.replay_733, 300_000_000, 50_000_000_000_000),
        (841, args.replay_841, 300_000_000, 1_000_000_000_000),
        (877, args.replay_877, 100_000_000, 1_000_000_000_000),
        (997, args.replay_997, 350_000_000, 5_000_000_000_000),
    ):
        if not enabled:
            continue
        verifier = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
        verifier['verify_strong_connectivity'](residual)
        if second in (631, 877, 997):
            fifth = run_path(str(directory / f'erdos1052-residual-4033-fifth-73-{second}.py'))
            fifth['verify']()
        else:
            fifth = run_path(str(directory / 'erdos1052-residual-4033-fifth-73.py'))
            fifth['verify']((second,))
        certified = exclusions.get(second, frozenset())
        if second == 757:
            three_slot = run_path(str(directory / 'erdos1052-residual-4033-232681.py'))
            for fourth in (232681, 232741, 233161, 233437, 233917, 234217):
                three_slot['verify'](fourth)
                certified = certified | {(73, 757, 1753, fourth)}
            six_supports = run_path(str(directory / 'erdos1052-residual-4033-233641.py'))
            for fourth in six_supports['ADDITIONAL_FLOORS']:
                six_supports['verify'](fourth)
                certified = certified | {(73, 757, 1753, fourth)}
            certified = certified | {(73, 757, 1753, fourth)
                                     for fourth in six_supports['verify_block']()}
        if second == 997:
            local = run_path(str(directory / 'erdos1052-residual-4033-73-997-39601.py'))
            local['verify']()
            certified = certified | {(73, 997, 1153, 39601)}
        large_prefixes = {
            841: (((73, 841, 1453, 54517, 35381377),), 10_000_000_000_000),
        }
        if second in large_prefixes:
            large_starts, large_factor_limit = large_prefixes[second]
            assert not verifier['verify_prefixes'](
                large_starts, residual, primes_below, factor_counts, 1_500_000,
                segment_limit=segment_limit, factor_limit=large_factor_limit,
                require_strong=True, minimum_repeated=5,
            )
            certified = certified | set(large_starts)
        open_prefixes = verifier['verify_prefixes'](
            [(73, second)], residual, primes_below, factor_counts, 1_500_000,
            segment_limit=segment_limit, factor_limit=factor_limit,
            require_strong=True, minimum_repeated=5, certified_exclusions=certified,
        )
        print(f'Remaining open starts: {tuple(open_prefixes)}')


if __name__ == '__main__':
    main()
