"""Restrict the three-slot prefixes after (73, 757, 1753)."""

from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path




def certify_successor_factors(trial_factor):
    """Prove the factorisations that would need long trial division."""
    large = 34_204_751_749_540_297
    precursor = 475_065_996_521_393

    def certify(number, predecessor, known):
        assert prod(p**e for p, e in predecessor.items()) == number - 1
        assert all(p in known or trial_factor(p) == {p: 1} for p in predecessor)
        # A witness for each prime in the complete predecessor forces
        # every prime divisor of number to be 1 modulo number - 1.
        witnesses = [a for a in range(2, 100) if pow(a, number - 1, number) == 1]
        assert all(any(gcd(pow(a, (number - 1) // p, number) - 1, number) == 1 for a in witnesses)
                   for p in predecessor)

    certify(precursor, {2: 4, 41: 1, 10687: 1, 67763261: 1}, set())
    certify(large, {2: 3, 3: 2, precursor: 1}, {precursor})
    certified = {
        116719**4 + 1: {2: 1, 2713: 1, large: 1},
        large + 1: {2: 1, 17: 1, 47: 1, 31567: 1, 678072853: 1},
    }
    for value, decomposition in certified.items():
        assert prod(p**e for p, e in decomposition.items()) == value
        assert all(p == large or trial_factor(p) == {p: 1} for p in decomposition)
    return certified


def verify_shape(fourth):
    prefix = (73, 757, 1753, fourth)
    new_base = {
        232681: 116341, 232741: 116371, 233161: 1597,
        233437: 116719, 233917: 116959, 234217: 117109,
    }[fourth]
    base_floors = {37: 3, 109: 4, 379: 2, 877: 2, new_base: 2}
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    support = run_path(str(directory / 'erdos1052-residual-4033-757-prefixes.py'))
    trial_factor, primes_below = binary['factor_counts'], gaps['primes_below']
    certified = certify_successor_factors(trial_factor) if fourth == 233437 else {}
    if fourth == 234217:
        # A trial factorization from scratch would take far longer here.
        # Verify the full successor and each of its small factors.
        decomposition = {2: 1, 3089: 1, 99817: 1, 337369: 1, 904073: 1}
        assert prod(p**e for p, e in decomposition.items()) == new_base**4 + 1
        assert all(trial_factor(p) == {p: 1} for p in decomposition)
        certified[new_base**4 + 1] = decomposition

    def factors(value):
        return Counter(certified[value]) if value in certified else trial_factor(value)

    possible_prime = pure['could_be_prime']
    abundance, allowed = support['abundance'], support['allowed']
    least_power, valuation = support['least_power'], support['valuation']
    smooth_parts = residual['smooth_parts']
    known = base_floors.keys() | set(prefix)
    target = residual['TARGET'] / prod(map(abundance, prefix))
    low = (1 / (target - 1)).__ceil__()

    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factors)
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == residual['RESERVED']
    assert factors(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    incoming = Counter({37: 1, 109: 1})
    for value in prefix:
        assert factors(value) == {value: 1}
        outgoing = factors(value + 1).copy()
        assert outgoing.pop(2) == 1
        incoming.update(outgoing)
    if fourth == 233161:
        assert incoming.pop(73) == 1
    assert incoming == {37: 2, 109: 1, 379: 1, 877: 1, new_base: 1}
    assert incoming.keys().isdisjoint(prefix) and max(incoming) < prefix[-1]
    assert residual['COST'] - len(prefix) == 8
    assert target.numerator % 3 == target.denominator % 3 != 0

    def smooth_values(lower, upper, bases):
        return support['smooth_successors'](smooth_parts, lower, upper, bases)

    def bound(floors, unit_cost=True):
        return prod(abundance(least_power(p, e, low, unit_cost)) for p, e in floors.items())

    period = lcm(*(p - 1 for p in (*residual['RESERVED'], 109)))

    def can_return_109(p):
        return any(pow(p, e, 109) == 108 and allowed(pow(p, e, 4 * 1365)) for e in range(period))

    # Six-component tails have exactly one unforced slot. Each initial
    # minimum compulsory power forces more than one extra base.
    floors = base_floors.copy()
    for p, e in floors.items():
        value = least_power(p, e, low, unit_cost=False)
        assert len(factors(value + 1).keys() - known - {2}) > 1
        floors[p] = valuation(value, p) + 1
    relative = target / bound(floors, unit_cost=False)
    assert relative > 1
    high = (1 / (relative - 1)).__floor__()
    for cost in (1, 2, 3):
        step = 2**cost
        for odd_part in smooth_parts((high + 1) // step, tuple(sorted(known))):
            value = step * odd_part - 1
            if value >= low and gcd(value * (value + 1), 1365) == 1:
                assert len(factors(value)) > 1, value
    print('No six-component tail. The eight remaining components have unit cost.', flush=True)

    # Eight components leave three unforced slots. Test the lowest five
    # mandatory powers against the extra bases forced by their successors.
    floors = base_floors.copy()
    for base in (877, 109, new_base, 379, 37):
        value = least_power(base, floors[base], low)
        extra = factors(value + 1).keys() - known - {2}
        if len(extra) > 3:
            floors[base] = valuation(value, base) + 1
            continue
        assert len(extra) in (2, 3)
        free = 3 - len(extra)
        extended = floors.copy()
        for p in extra:
            can_be_simple = p >= low and allowed(p) and len(factors(p + 1).keys() - known - extra - {2}) <= free
            extended[p] = 1 if can_be_simple else 2
        if fourth in (233437, 233917, 234217):
            for p, exponent in extended.items():
                if p == base:
                    continue
                power = least_power(p, exponent, low)
                while abundance(value) * abundance(power) >= target:
                    power = least_power(p, valuation(power, p) + 1, low)
                extended[p] = valuation(power, p)
        cap = abundance(value) * bound({p: e for p, e in extended.items() if p != base})
        if free == 0:
            if cap >= target:
                visible = extended.keys() | set(prefix)
                minima = []
                for p, e in extended.items():
                    if p == base:
                        continue
                    w = least_power(p, e, low)
                    while w < 1_000_000_000_000_000 and factors(w + 1).keys() - visible - {2}:
                        w = least_power(p, valuation(w, p) + 1, low)
                    minima.append(w)
                cap = abundance(value) * prod(map(abundance, minima))
            assert cap < target, (fourth, base)
        else:
            relative = target / cap
            assert relative > 1
            start = max(low, (1 / (target / abundance(value) - 1)).__ceil__())
            stop = (1 / (relative - 1)).__floor__()
            bases = extended.keys() | set(prefix)
            for w in smooth_values(start, stop, bases):
                roots = factors(w)
                if len(roots) != 1 or not roots.keys().isdisjoint(bases):
                    continue
                assert fourth in (233437, 233917, 234217)
                active_bases = bases | roots.keys()
                low_phases = {4: {41, 1721441}, 8: {17, 97}, 16: {1601}}
                # The exponent is divisible by four. Below each successive
                # multiple of 32, the smaller phases need extra support.
                floor = extended[109]
                first_compatible = next(
                    e for e in range(4 * ((floor + 3) // 4), floor + 32, 4)
                    if e % 32 == 0 or low_phases[e & -e] <= active_bases
                )
                recipients = sum(p % 109 == 1 for p in active_bases)
                supplied = 1 + sum(valuation(p + 1, 109) for p in (*prefix, w))
                supplied += sum(valuation(p**108 - 1, 109) + recipients
                                for p in extended.keys() - {109} if can_return_109(p))
                assert supplied < first_compatible, (base, w, supplied, first_compatible)
        floors[base] = valuation(value, base) + 1
    cap = bound(floors)
    assert target > cap

    assert not any(can_return_109(p) for p in floors.keys() - {109, 1597})
    if new_base == 1597:
        # A returning 1597 power forces both 17 and 47. Neither could
        # be simple here, so one optional repeated base is insufficient.
        returning = [e for e in range(period)
                     if pow(1597, e, 109) == 108 and allowed(pow(1597, e, 4 * 1365))]
        assert all(e % 2 for e in returning)
        assert factors(1598) == {2: 1, 17: 1, 47: 1}
        assert {17, 47}.isdisjoint(known) and low > 47
    assert all(109 not in factors(p + 1) for p in prefix)
    assert {41, 1721441, 17, 97, 1601}.isdisjoint(known)
    assert 1721441 < low

    def cap_first(relative, slots):
        return (slots * relative / (relative - 1)).__floor__()

    def minimum_for(relative):
        return (1 / (relative - 1)).__ceil__()

    def maximum_for(relative):
        return (1 / (relative - 1)).__floor__()

    # Three unforced simples leave no new repeated base available to
    # absorb the low exponent classes at 109.
    triples = 0
    for first in smooth_values(low, cap_first(target / cap, 3), known):
        if not possible_prime(first):
            continue
        remaining = target / abundance(first)
        if remaining <= 1:
            continue
        assert remaining > cap
        for second in smooth_values(max(first + 1, minimum_for(remaining)),
                                    cap_first(remaining / cap, 2), known | {first}):
            if not possible_prime(second):
                continue
            last = remaining / abundance(second)
            if last <= 1:
                continue
            assert last > cap
            for third in smooth_values(max(second + 1, minimum_for(last)),
                                       maximum_for(last / cap), known | {first, second}):
                if possible_prime(third):
                    triples += 1
                    assert 1 + sum(valuation(p + 1, 109) for p in (first, second, third)) < 32
    print(f'No all-simple optional triple ({triples} compatible abundance intervals).', flush=True)

    # Exactly one new repeated base leaves two simple atoms. Delete the
    # new base's power and any simple suppliers and ancestors to bound it.
    base_cutoff = 1_000_000_000
    for removed in range(3):
        loss = cap * abundance(base_cutoff**2) * abundance(2 * base_cutoff - 1)**removed
        _, possible = residual['forest_interval'](
            tuple(sorted(floors)), residual['TARGET'] / loss, residual['TARGET'], 6 - removed, set(),
            lambda p: p >= low and allowed(p) and possible_prime(p), simple_prefix=prefix,
        )
        assert not possible

    # Minimal-order LTE grants at most five baseline copies and two
    # primitive-factor increments to the only new repeated base. If the
    # 109 exponent has valuation four, its forced base 1601 cannot return.
    assert support['upper_baseline'](base_cutoff) == 5
    assert not can_return_109(1601)
    assert 1 + 5 + 2 + 2 * 7 < 32 and 1 + 2 * 7 < 16
    horizon = 2 * 109**8 - 1
    simple_loss = abundance(horizon)

    def repeated_powers(upper):
        for base in primes_below(isqrt(upper) + 1):
            if base in known or base in residual['RESERVED']:
                continue
            value = least_power(base, 2, low)
            while value <= upper:
                if allowed(value):
                    yield base, value
                value *= base

    # If both optional simples reach the horizon, neither can occur in
    # the successor of the remaining power in its necessary interval.
    relative = target / (cap * simple_loss**2)
    assert relative > 1 and maximum_for(relative) + 1 < horizon
    for base, power in repeated_powers(maximum_for(relative)):
        assert factors(power + 1).keys() - known - {2}, (base, power)

    # Otherwise one retained simple is below the horizon. Split according
    # to the size of the new repeat, using its small power or the narrow
    # retained-prime interval to enumerate each pair.
    power_cutoff = 100_000_000_000
    assert power_cutoff + 1 < horizon
    tested = 0
    for base, power in repeated_powers(power_cutoff):
        tested += 1
        extra = factors(power + 1).keys() - known - {2}
        remaining = target / abundance(power)
        if len(extra) > 1 or remaining <= 1:
            continue
        relative = remaining / (cap * simple_loss)
        first = max(low, minimum_for(remaining))
        last = min(horizon - 1, maximum_for(relative)) if relative > 1 else horizon - 1
        if extra:
            candidates = [p for p in extra if first <= p <= last and allowed(p)]
        else:
            candidates = smooth_values(first, last, known | {base})
        for simple in candidates:
            if possible_prime(simple):
                assert factors(simple + 1).keys() - known - {base, 2}, (base, power, simple)
    print(f'No small optional repeat with two simple atoms ({tested} powers).', flush=True)

    relative = target / (cap * simple_loss * abundance(power_cutoff))
    assert relative > 1
    upper = maximum_for(relative)
    if fourth in (233917, 234217):
        # Neither forced successor at exponent four of 877 can be simple.
        # They fall outside the small and the large simple intervals.
        assert 7057 < low <= upper < 41912953 < horizon
    segment = bytearray(b'\x01') * (upper - low + 1)
    for prime in (2, *primes_below(isqrt(upper) + 1)):
        offset = max(prime**2, ((low + prime - 1) // prime) * prime) - low
        if offset < len(segment):
            segment[offset::prime] = b'\x00' * (1 + (len(segment) - 1 - offset) // prime)
    assert factors(877**4 + 1) == {2: 1, 7057: 1, 41912953: 1}
    assert factors(877 + 1) == {2: 1, 439: 1} and (877**2 + 1) % 5 == 0
    if new_base == 1597:
        assert (1597**2 + 1) % 5 == 0
        assert factors(1597**4 + 1) == {2: 1, 281: 1, 11573996561: 1}
        assert 281 < low and upper < 11573996561 < horizon
        assert {281, 11573996561}.isdisjoint(known)
    tested = 0
    for offset, is_prime in enumerate(segment):
        simple = low + offset
        if not is_prime or not allowed(simple):
            continue
        extra = factors(simple + 1).keys() - known - {2}
        remaining = target / abundance(simple)
        if len(extra) > 1 or remaining <= 1:
            continue
        first = max(power_cutoff + 1, minimum_for(remaining))
        relative = remaining / (cap * simple_loss)
        last = maximum_for(relative) if relative > 1 else None
        if last is not None and first > last:
            continue
        assert len(extra) == 1, simple
        [base] = extra
        power = least_power(base, 2, first)
        if last is not None and power > last:
            continue
        tested += 1
        tighter = floors.copy()
        if base not in {17, 19}:
            tighter[37] = 16
        if base != 439:
            tighter[877] = 8
        if new_base == 1597:
            # The factor 281 would need the one optional repeated slot,
            # and the other factor falls between the two simple ranges.
            tighter[1597] = 8
        assert abundance(simple) * abundance(power) * simple_loss * bound(tighter) < target, (simple, base)
    print(f'No large optional repeat with two simple atoms ({tested} retained-prime supports).', flush=True)

    # With all eight future components repeated, the ordinary exact replay
    # enumerates prime powers only and excludes the branch.
    replay['verify_strong_connectivity'](residual)
    assert not replay['verify_prefixes'](
        [prefix], residual, primes_below, factors, 400_000, segment_limit=6_000_000_000,
        factor_limit=1_000_000_000_000, require_strong=True, minimum_repeated=8, unit_cost_only=True,
    )
    print(f'{prefix}: any completion needs exactly seven repeated bases and one later simple prime.')
    return floors


def verify(fourth=232681):
    floors = verify_shape(fourth)
    if fourth == 233437:
        remaining = Path(__file__).with_name('erdos1052-residual-4033-233437-two.py')
        run_path(str(remaining))['verify'](floors)
    else:
        remaining = Path(__file__).with_name('erdos1052-residual-4033-232681-two.py')
        run_path(str(remaining))['verify'](
            fourth, verified_floors=floors if fourth in (233917, 234217) else None,
        )


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--fourth', type=int, choices=(232681, 232741, 233161, 233437, 233917, 234217),
                        default=232681)
    args = parser.parse_args()
    verify(args.fourth)
