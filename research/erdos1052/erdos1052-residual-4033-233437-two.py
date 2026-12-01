"""Exclude exactly seven repeats after (73, 757, 1753, 233437)."""

from bisect import bisect_right
from collections import Counter
from math import isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


PREFIX = (73, 757, 1753, 233437)
RAISED_FLOORS = {37: 6, 109: 5, 379: 5, 877: 4, 116719: 5}


def verify(floors):
    """Exclude exactly seven repeats under the certified exponent floors."""
    if not __debug__:
        raise RuntimeError('Run without Python -O so the certificate assertions are checked.')
    assert floors == RAISED_FLOORS
    directory = Path(__file__).resolve().parent
    integer_root = run_path(str(directory / 'erdos1052-residual-4033-232681-two.py'))['integer_root']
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
    target = residual['TARGET'] / prod(map(abundance, PREFIX))
    cutoff = (1 / (target - 1)).__ceil__()

    incoming = Counter({37: 1, 109: 1})
    for value in PREFIX:
        assert factor_counts(value) == {value: 1}
        outgoing = factor_counts(value + 1).copy()
        assert outgoing.pop(2) == 1
        incoming.update(outgoing)
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == reserved
    assert incoming == {37: 2, 109: 1, 379: 1, 877: 1, 116719: 1}
    assert incoming.keys().isdisjoint(PREFIX) and max(incoming) < PREFIX[-1]
    assert residual['COST'] == 12 and target.numerator % 3 == target.denominator % 3 != 0
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)

    # Seven repeats and four fixed simples give at least eleven components.
    # Even parity forces twelve, all of unit dyadic cost. Thus two repeats
    # and one simple supplement the five mandatory repeated bases.
    known = set(floors) | set(PREFIX)

    def smooth_values(minimum, maximum, bases):
        return support['smooth_successors'](smooth_parts, minimum, maximum, bases)

    def bound(exponents):
        return prod(abundance(least_power(p, e, cutoff)) for p, e in exponents.items())

    # The low exponent phases at 109 constrain which optional bases can
    # return 109. All fixed vertices are unavailable as primitive-factor
    # recipients because none is 1 modulo 109.
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    period = lcm(*(p - 1 for p in (*reserved, 109)))

    def can_return_109(p):
        return any(pow(p, e, 109) == 108 and allowed(pow(p, e, 4 * prod(reserved))) for e in range(period))

    assert not any(can_return_109(p) for p in (floors.keys() - {109}) | {41, 1721441, 17, 97, 1601})
    assert all(p % 109 != 1 for p in known | {1601})
    assert all((p + 1) % 109 for p in PREFIX)
    assert factor_counts(37**8 + 1) == {2: 1, 17: 1, 103308219233: 1}
    assert factor_counts(877**4 + 1) == {2: 1, 7057: 1, 41912953: 1}
    assert factor_counts(37 + 1) == {2: 1, 19: 1}
    assert factor_counts(877 + 1) == {2: 1, 439: 1} and (877**2 + 1) % 5 == 0
    assert {17, 19, 41, 89, 97, 439, 1601, 7057, 10529, 1721441, 41912953, 103308219233}.isdisjoint(known)

    base_cutoff = 10_000_000_000
    assert max(41, 1721441, 17, 97, 1601, 7057, 41912953) < cutoff < base_cutoff < 103308219233
    assert (103308219233 + 1) % 3 == 0
    assert support['upper_baseline'](base_cutoff) == 5
    # LTE separates the baseline at each returning base from the lifts
    # contributed by its exponent. Each lift requires a distinct primitive
    # prime that is 1 modulo 109. A base returning 109 cannot be a recipient.
    # Valuations two and three at 109 fix the optional support to
    # {41,1721441} or {17,97}. None of these bases can return 109.
    # Valuation four requires 1601, which cannot return or absorb a
    # primitive prime. The other supplier can make at most one lift, so
    # the simple must return and therefore cannot absorb a lift either.
    assert 16 - 1 - (5 + 1) > 0 and 16 - 1 - 5 == 10
    # At exponent 32 or higher, two returning bases allow at most
    # one primitive recipient apiece. A single returning base allows two.
    # Exponent eight is the lowest admissible phase under these floors.
    assert 8 - 1 == 7 and 12 - 1 >= 7
    assert 32 - 1 - 2 * (5 + 1) >= 7 and 32 - 1 - (5 + 2) >= 7
    horizon = 2 * 109**7 - 1

    # At exponent eight, 37 forces an optional base above base_cutoff.
    # At exponent four, 877 fixes both optional bases as 7057 and 41912953.
    for p in (7057, 41912953):
        assert p < cutoff
    assert bound(floors | {7057: 2, 41912953: 2}) * abundance(horizon) < target
    generic = {**floors, 37: 7, 877: 5}
    generic_cap = bound(generic)
    relative = target / (generic_cap * abundance(horizon))
    assert relative > 1
    bounded_upper = (2 * relative / (relative - 1)).__floor__()
    large_cap = bound(generic) * abundance(base_cutoff**2)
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
    print(f'{PREFIX}: two bounded new bases excluded ({checked} first powers).', flush=True)

    # With a large optional base, exponent eight at 37 forces one
    # exceptional pair. Both destinations must repeat, since 17 is below
    # the simple cutoff and the larger destination would supply 3.
    exceptional = {17, 103308219233}
    ratio = target / bound({**generic, 37: 8} | {p: 2 for p in exceptional})
    assert ratio > 1
    maximum = (1 / (ratio - 1)).__floor__()
    assert not any(possible_prime(p) for p in smooth_values(cutoff, maximum, known | exceptional))

    # For the remaining pairs, let b be the larger optional base.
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
            improved = {**generic, 37: 7 if smaller == 19 else 16,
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
    print(f'{PREFIX}: two new bases with a large base excluded ({simple_first_count} first simple candidates).',
          flush=True)
