"""Exclude two unforced repeated bases after selected fourth components."""

from bisect import bisect_right
from collections import Counter
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


def integer_root(value, exponent):
    if exponent == 1:
        return value
    low, high = 0, 1 << ((value.bit_length() + exponent - 1) // exponent)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**exponent <= value:
            low = middle
        else:
            high = middle
    return low


def verify(fourth=232681, *, verified_floors=None):
    if not __debug__:
        raise RuntimeError('Run without Python -O so the certificate assertions are checked.')
    assert fourth in (232681, 232741, 233161, 233917, 234217)
    supplies_73 = fourth == 233161
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    pure = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    support = run_path(str(directory / 'erdos1052-residual-4033-757-prefixes.py'))
    factor_counts, primes_below = binary['factor_counts'], gaps['primes_below']
    possible_prime = pure['could_be_prime']
    abundance, allowed = support['abundance'], support['allowed']
    least_power, valuation = support['least_power'], support['valuation']
    smooth_parts = residual['smooth_parts']
    reserved = residual['RESERVED']
    prefix = (73, 757, 1753, fourth)
    fourth_base = (fourth + 1) // (2 * 73 if supplies_73 else 2)
    target = residual['TARGET'] / prod(map(abundance, prefix))
    cutoff = (1 / (target - 1)).__ceil__()

    incoming = Counter({37: 1, 109: 1})
    for value in prefix:
        assert factor_counts(value) == {value: 1}
        outgoing = factor_counts(value + 1).copy()
        assert outgoing.pop(2) == 1
        if value == fourth and supplies_73:
            # The prefix already contains 73 as a simple prime, and
            # this successor supplies its full exponent.
            assert outgoing.pop(73) == 1
        incoming.update(outgoing)
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    assert incoming == {37: 2, 109: 1, 379: 1, 877: 1, fourth_base: 1}
    assert incoming.keys().isdisjoint(prefix) and max(incoming) < prefix[-1]
    assert residual['COST'] == 12 and target.numerator % 3 == target.denominator % 3 != 0
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)

    # Seven repeats and four fixed simples give at least eleven components.
    # Even parity forces twelve, all of unit dyadic cost. Thus two repeats
    # and one simple supplement the five mandatory repeated bases.
    floors = {p: max(2, incoming[p], {37: 3, 109: 4}.get(p, 0)) for p in incoming}
    known = set(floors) | set(prefix)

    def smooth_values(minimum, maximum, bases):
        return support['smooth_successors'](smooth_parts, minimum, maximum, bases)

    def bound(exponents):
        return prod(abundance(least_power(p, e, cutoff)) for p, e in exponents.items())

    if fourth in (233917, 234217):
        # The shape replay already excluded the low powers, including
        # their last free components by a support-specific return bound.
        extra_floor = 3 if fourth == 233917 else 5
        assert verified_floors == {37: 6, 109: 5, 379: 5, 877: 4, fourth_base: extra_floor}
        floors = verified_floors
    else:
        assert verified_floors is None
        # Certify the raised floors directly. If a candidate power forces two
        # or three extra bases, assign the best possible abundances to them.
        # Any remaining free component must be a supported prime, or outside
        # the computed interval. A forced extra below the low bound cannot be
        # simple and must receive a repeated power.
        for base in (877, 109, fourth_base, 379, 37):
            value = least_power(base, floors[base], cutoff)
            extra = factor_counts(value + 1).keys() - known - {2}
            assert len(extra) in (2, 3)
            free = 3 - len(extra)
            enlarged = floors.copy()
            for p in extra:
                can_be_simple = p >= cutoff and allowed(p) and len(factor_counts(p + 1).keys() - known - extra - {2}) <= free
                enlarged[p] = 1 if can_be_simple else 2
            cap = abundance(value) * bound({p: e for p, e in enlarged.items() if p != base})
            if free == 0:
                if cap >= target:
                    # All slots are spoken for. Below the search limit,
                    # every successor factor must belong to this support.
                    visible = enlarged.keys() | set(prefix)
                    minima = []
                    for p, e in enlarged.items():
                        if p == base:
                            continue
                        power = least_power(p, e, cutoff)
                        while power < 10**15 and factor_counts(power + 1).keys() - visible - {2}:
                            power = least_power(p, valuation(power, p) + 1, cutoff)
                        minima.append(power)
                    cap = abundance(value) * prod(map(abundance, minima))
                assert cap < target, (fourth, base)
            else:
                relative = target / cap
                assert relative > 1
                first = max(cutoff, (1 / (target / abundance(value) - 1)).__ceil__())
                last = (1 / (relative - 1)).__floor__()
                bases = enlarged.keys() | set(prefix)
                assert all(len(factor_counts(w)) != 1 or not factor_counts(w).keys().isdisjoint(bases)
                           for w in smooth_values(first, last, bases)), base
            floors[base] = valuation(value, base) + 1
        assert floors == {37: 8, 109: 5 if supplies_73 else 9, 379: 5, 877: 4,
                          fourth_base: {232681: 3, 232741: 5, 233161: 4}[fourth]}

    # The low exponent phases at 109 constrain which optional bases can
    # return 109. All fixed vertices are unavailable as primitive-factor
    # recipients because none is 1 modulo 109.
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def can_return_109(p):
        return any(pow(p, e, 109) == 108 and allowed(pow(p, e, 4 * prod(reserved))) for e in range(period))

    assert not any(can_return_109(p) for p in (floors.keys() - {109, 1597}) | {41, 1721441, 17, 97, 1601})
    assert all(p % 109 != 1 for p in known | {1601})
    assert all((p + 1) % 109 for p in prefix)
    assert factor_counts(37**8 + 1) == {2: 1, 17: 1, 103308219233: 1}
    assert factor_counts(877**4 + 1) == {2: 1, 7057: 1, 41912953: 1}
    assert factor_counts(37 + 1) == {2: 1, 19: 1}
    assert factor_counts(877 + 1) == {2: 1, 439: 1} and (877**2 + 1) % 5 == 0
    assert {17, 19, 41, 89, 97, 439, 1601, 7057, 10529, 1721441, 41912953, 103308219233}.isdisjoint(known)

    base_cutoff = 10_000_000_000
    assert cutoff < base_cutoff < 103308219233
    if fourth in (233917, 234217):
        # If 41912953 were simple, it would force two further repeated
        # bases alongside 7057, exceeding the two optional bases.
        assert factor_counts(41912954) == {2: 1, 229: 1, 91513: 1}
        assert max(7057, 229, 91513) < cutoff < 41912953 < base_cutoff
        assert {7057, 229, 91513}.isdisjoint(known)
    else:
        assert max(7057, 41912953) < cutoff
    assert (103308219233 + 1) % 3 == 0
    assert support['upper_baseline'](base_cutoff) == 5
    # Valuations two and three at 109 fix the optional support to
    # {41,1721441} or {17,97}. None of these bases can return 109.
    # Valuation four requires 1601, which cannot return or absorb a
    # primitive prime. The other supplier can make at most one lift, so
    # the simple must return and therefore cannot absorb a lift either.
    assert 16 - 1 - (5 + 1) > 0 and 16 - 1 - 5 == 10
    if supplies_73:
        # At 1597 every return phase is odd and forces both 17 and
        # 47. Those bases cannot both occur in any valuation-two,
        # valuation-three, or valuation-four support at 109. At exponent
        # 32 or higher, at most three repeated bases can return and each
        # has at most three primitive recipients (two optional repeated
        # bases and the later simple).
        assert factor_counts(1597 + 1) == {2: 1, 17: 1, 47: 1}
        assert all(e % 2 for e in range(period) if pow(1597, e, 109) == 108)
        assert max(17, 47, 1601, 1721441) < cutoff
        assert 8 - 1 == 7 and 12 - 1 >= 7 and 32 - 1 - 3 * (5 + 3) == 7
        horizon = 2 * 109**7 - 1
    elif fourth in (233917, 234217):
        # Exponent eight at 109 requires two non-returning bases and
        # leaves at least seven returns to the later simple.
        assert 8 - 1 == 7 and 12 - 1 >= 7
        assert 32 - 1 - 2 * (5 + 1) >= 7 and 32 - 1 - (5 + 2) >= 7
        horizon = 2 * 109**7 - 1
    else:
        # At exponent 32 or higher, the primitive-factor budget allows
        # one lift per repeated supplier if both return, or at most two
        # when just one returns. Exponent eight is below the proven floor.
        assert 32 - 1 - 2 * (5 + 1) >= 10 and 32 - 1 - (5 + 2) >= 10
        assert 12 - 1 >= 10
        horizon = 2 * 109**10 - 1

    # At exponent eight, 37 forces an optional base above base_cutoff.
    # At exponent four, 877 fixes both optional bases as 7057 and 41912953.
    assert bound(floors | {7057: 2, 41912953: 2}) * abundance(horizon) < target
    generic = {**floors, 37: 7 if fourth in (233917, 234217) else 9, 877: 5}
    generic_cap = bound(generic)
    relative = target / (generic_cap * abundance(horizon))
    assert relative > 1
    bounded_upper = (2 * relative / (relative - 1)).__floor__()
    large_generic = {**generic, 1597: 8} if supplies_73 else generic
    large_cap = bound(large_generic) * abundance(base_cutoff**2)
    large_upper = (2 * target / (target - large_cap)).__floor__()
    trial_primes = tuple(primes_below(isqrt(max(bounded_upper, large_upper)) + 1))

    def powers(first, last, exclude, forced=None, maximum_base=None):
        if last < first:
            return
        limit = isqrt(last)
        if forced is not None:
            primes = (forced,)
        elif limit <= trial_primes[-1]:
            primes = trial_primes[:bisect_right(trial_primes, limit)]
        else:
            primes = primes_below(limit + 1)
        for p in primes:
            if p in exclude or p in reserved or p == 2 or (maximum_base is not None and p >= maximum_base):
                continue
            value = least_power(p, 2, first)
            while value <= last:
                if allowed(value):
                    yield p, value
                value *= p

    checked = 0
    for a, first in powers(cutoff, bounded_upper, known, maximum_base=base_cutoff):
        checked += 1
        # first and second are smaller than the omitted simple, so their
        # successors may name only the known support and the other base.
        assert first + 1 < horizon
        extra = factor_counts(first + 1).keys() - known - {2}
        if len(extra) > 1:
            continue
        remaining = target / abundance(first)
        if remaining <= 1:
            continue
        ratio = relative / abundance(first)
        assert ratio > 1, first
        minimum = max(first + 1, (1 / (remaining - 1)).__ceil__())
        maximum = (1 / (ratio - 1)).__floor__()
        assert maximum + 1 < horizon, first
        forced = next(iter(extra), None)
        for b, second in powers(minimum, maximum, known | {a}, forced, base_cutoff):
            assert factor_counts(second + 1).keys() - known - {a, b, 2}, (a, first, b, second)
    print(f'{fourth}: two bounded new bases excluded ({checked} first powers).', flush=True)

    # Let b be the larger optional repeated base, now at least the
    # cutoff. Exponent eight at 37 forces one exceptional support.
    # At 1597 odd exponents force two bases below the cutoff and
    # valuation one is forbidden by 5. Exponent four forces a second
    # exceptional support, whose larger prime would supply 3 if simple.
    exceptional_supports = [({17, 103308219233}, {**large_generic, 37: 8})]
    if supplies_73:
        assert (1597**2 + 1) % 5 == 0
        assert factor_counts(1597**4 + 1) == {2: 1, 281: 1, 11573996561: 1}
        assert 281 < cutoff < base_cutoff < 11573996561 and (11573996561 + 1) % 3 == 0
        exceptional_supports.append(({281, 11573996561}, generic))
    for exceptional, exponents in exceptional_supports:
        ratio = target / bound(exponents | {p: 2 for p in exceptional})
        assert ratio > 1
        maximum = (1 / (ratio - 1)).__floor__()
        assert not any(possible_prime(p) for p in smooth_values(cutoff, maximum, known | exceptional))

    # In all other large-b cases, the tightened generic floors hold.
    # A simple that supplies b has value at least 2b-1. Removing it and
    # b's repeated component bounds the remaining power below both, so
    # that power's successor cannot name either new destination.
    ratio = target / (large_cap * abundance(2 * base_cutoff - 1))
    assert ratio > 1
    maximum = (1 / (ratio - 1)).__floor__()
    assert maximum < base_cutoff
    for a, value in powers(cutoff, maximum, known):
        assert factor_counts(value + 1).keys() - known - {2}, (a, value)

    # If the simple does not supply b, one of it and the smaller repeat
    # power is at most large_upper. A repeated power below the simple
    # has a fully known successor, and no such power lies in this band.
    assert large_upper < base_cutoff
    for a, value in powers(cutoff, large_upper, known):
        assert factor_counts(value + 1).keys() - known - {2}, (a, value)

    simple_first_count = 0

    def check_first_simple(p, smaller=None):
        nonlocal simple_first_count
        simple_first_count += 1
        remaining = target / abundance(p)
        if remaining <= 1:
            return
        cap = large_cap
        if smaller is not None:
            # Neither 37 nor 877 can have an odd exponent without 19
            # or 439 respectively. Any low phase at 109 needs 1601,
            # since the other low-phase pairs are below base_cutoff.
            improved = {**large_generic, 37: generic[37] if smaller == 19 else 16,
                        877: 5 if smaller == 439 else 8, 109: 16 if smaller == 1601 else 32}
            cap = bound(improved) * abundance(base_cutoff**2)
        ratio = remaining / cap
        assert ratio > 1, (p, smaller)
        minimum = max(p + 1, (1 / (remaining - 1)).__ceil__())
        maximum = (1 / (ratio - 1)).__floor__()
        assert smaller is not None or maximum < base_cutoff, (p, maximum)
        for a, value in powers(minimum, maximum, known | {p}, forced=smaller):
            assert value < base_cutoff and factor_counts(value + 1).keys() - known - {2, p}, (p, a, value)

    for p in smooth_values(cutoff, large_upper, known):
        if possible_prime(p):
            check_first_simple(p)

    # A first simple with a new factor has p+1=2*c*a^k, where c is
    # supported on the known bases. As a increases, its joint abundance
    # with a^2 decreases, which bounds the range exactly by bisection.
    ratio = target / large_cap
    cores = smooth_parts((large_upper + 1) // 2, tuple(sorted(known)))
    for core in cores:
        exponent = 1
        while 2 * core * 11**exponent - 1 <= large_upper:
            first = max(11, integer_root(cutoff // (2 * core), exponent) + 1)
            last = integer_root((large_upper + 1) // (2 * core), exponent)
            low, high = first, last
            while low <= high:
                middle = (low + high) // 2
                joint = abundance(2 * core * middle**exponent - 1) * abundance(middle**2)
                if joint >= ratio:
                    low = middle + 1
                else:
                    high = middle - 1
            for a in range(first, high + 1):
                if a in known or a in reserved or a % 2 == 0 or not possible_prime(a):
                    continue
                p = 2 * core * a**exponent - 1
                if not allowed(p) or not possible_prime(p):
                    continue
                if any(a % q == 0 for q in trial_primes[:bisect_right(trial_primes, isqrt(a))]):
                    continue
                if abundance(p) * abundance(least_power(a, 2, p + 1)) >= ratio:
                    check_first_simple(p, a)
            exponent += 1
    print(f'{fourth}: two new bases with a large base excluded ({simple_first_count} first simple candidates).',
          flush=True)


if __name__ == '__main__':
    verify()
