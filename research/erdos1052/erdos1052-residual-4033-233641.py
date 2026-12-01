"""Exclude selected fourth components after (73, 757, 1753)."""

from argparse import ArgumentParser
from collections import Counter
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


ADDITIONAL_FLOORS = {
    233641: {197: 5, 593: 5},
    233881: {11: 9, 10631: 3},
    233941: {53: 9, 2207: 5},
    234193: {19: 9, 6163: 5},
}
FIRST_BLOCK_FOURTH = 234194
LAST_BLOCK_FOURTH = 238000
KNOWN_BASES = {37, 73, 109, 379, 757, 877, 1753}
SUPPORT_FACTOR_LIMIT = 10**14


def has_two_new_bases(fourth, factor_counts, allowed):
    if not allowed(fourth):
        return False
    odd_part = factor_counts((fourth + 1) // 2)
    return len(odd_part) == 2 and max(odd_part.values()) == 1 and KNOWN_BASES.isdisjoint(odd_part)


def verify(fourth):
    if not __debug__:
        raise RuntimeError('Run without Python -O so the certificate assertions are checked.')
    assert fourth > 1753
    has_recorded_floors = fourth in ADDITIONAL_FLOORS
    factor_limit = 10**15 if has_recorded_floors else SUPPORT_FACTOR_LIMIT
    directory = Path(__file__).resolve().parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-757-prefixes.py'))
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    could_be_prime = pure['could_be_prime']
    abundance, allowed = shared['abundance'], shared['allowed']
    least_power, valuation = shared['least_power'], shared['valuation']
    optional_interval, smooth_successors = shared['optional_interval'], shared['smooth_successors']
    upper_baseline = shared['upper_baseline']
    prefix = (73, 757, 1753, fourth)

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
    assert all(used.get(p) == 1 for p in prefix)
    assert has_two_new_bases(fourth, factor_counts, allowed)
    assert len(incoming) == 6 and all(incoming[p] == exponent
                                      for p, exponent in ((37, 2), (109, 1), (379, 1), (877, 1)))
    assert max(incoming) < prefix[-1] and binary['binary_group'](18, residual['TRANSFER'], set()) == residual['RESERVED']
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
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
            while value < factor_limit and factor_counts(value + 1).keys() - known - {2}:
                value = least_power(p, valuation(value, p) + 1, low, unit_cost=False)
            minima.append(value)
        full_support_cap = prod(map(abundance, minima))
    assert full_support_cap < target, (prefix, 'no optional atoms')

    # Each new successor base requires a distinct slot. Test the lowest
    # admissible powers against the one or two slots their successors fill.
    # A larger minimum can keep its full abundance bound without testing
    # its successor. Skipping that test cannot exclude a possibility.
    smallest = {base: least_power(base, exponent, low) for base, exponent in required.items()}
    if not has_recorded_floors:
        smallest = {base: value for base, value in smallest.items() if value <= factor_limit}
    new_bases = {base: factor_counts(value + 1).keys() - known - {2} for base, value in smallest.items()}
    for base in sorted(smallest, key=lambda base: -len(new_bases[base])):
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
        elif len(extras) > 2:
            required[base] = valuation(value, base) + 1
        elif len(extras) == 2:
            # Both optional bases are now known. Raise any minimum whose
            # successor leaves this fixed support before comparing abundance.
            visible = support.keys() | used_bases
            minima = []
            for p, e in support.items():
                if p == base:
                    continue
                power = least_power(p, e, low)
                while power < factor_limit and factor_counts(power + 1).keys() - visible - {2}:
                    power = least_power(p, valuation(power, p) + 1, low)
                minima.append(power)
            if abundance(value) * prod(map(abundance, minima)) < target:
                required[base] = valuation(value, base) + 1
    if has_recorded_floors:
        assert required == {37: 6, 109: 5, 379: 5, 877: 4} | ADDITIONAL_FLOORS[fourth]
    print(f'{prefix} after minimum-power tests: {required}', flush=True)

    def refined_cap(visible, free):
        minima = []
        for p, exponent in required.items():
            power = least_power(p, exponent, low)
            while power < SUPPORT_FACTOR_LIMIT and len(factor_counts(power + 1).keys() - visible - {2}) > free:
                power = least_power(p, valuation(power, p) + 1, low)
            minima.append(power)
        return prod(map(abundance, minima))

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
    assert all(needed - known and max(needed) < low for needed in constants.values())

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
                    if stop is None:
                        # The first repeat fixes any named extra base. Tighten
                        # the compulsory minima using the remaining support.
                        cap = refined_cap(support | extra, 1 - len(extra))
                        start, stop = optional_interval(target, cap, first)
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
    smooth_base_cap = max((isqrt(optional_interval(target, repeat_cap, p)[1]) for p in first_simple), default=0)
    base_cap = max((first_cap + 1) // 2, smooth_base_cap)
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


def verify_block(lower=FIRST_BLOCK_FOURTH, upper=LAST_BLOCK_FOURTH):
    """Exclude all fourths with two new bases in the inclusive interval."""
    assert 1753 < lower <= upper
    directory = Path(__file__).resolve().parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-757-prefixes.py'))
    fourths = tuple(p for p in gaps['primes_below'](upper + 1)
                    if p >= lower and has_two_new_bases(p, binary['factor_counts'], shared['allowed']))
    for fourth in fourths:
        verify(fourth)
    print(f'[{lower}, {upper}]: all {len(fourths)} fourths with two new bases are excluded.', flush=True)
    return fourths


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--fourth', type=int, help='check only this fourth component')
    selection.add_argument('--block', action='store_true', help='check the two-new-base interval')
    args = parser.parse_args()
    if args.block:
        verify_block()
    else:
        for fourth in ADDITIONAL_FLOORS if args.fourth is None else (args.fourth,):
            verify(fourth)
