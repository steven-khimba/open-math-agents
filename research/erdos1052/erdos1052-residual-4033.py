"""Certify small additional repeated bases in the D=4033 residual group."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 4033
RESERVED = frozenset((3, 5, 7, 13))
BASES = (37, 109)
SMALL_BASE_LIMIT = 15_000
SECOND_BASE_LIMIT = 10**10
FIXED_POWER_LIMIT = 150_000_000
COST = TRANSFER.bit_length()
TARGET = Fraction(1 << COST, TRANSFER)
SMALL_SIMPLE_LIMIT = int(1 / (TARGET - 1))


def twos(value):
    return (value & -value).bit_length() - 1


def avoids_reserved(value):
    return all((value + 1) % p for p in RESERVED)


def verify_mandatory_exponents():
    assert 37**2 % 5 == 4
    assert 109 % 5 == 4 and 109**2 % 13 == 12 and 109**4 % 13 == 1
    # The least exponents carrying -1 in these two groups are 54 and 18.
    assert pow(37, 54, 109) == 108 and pow(37, 36, 109) != 1
    assert pow(109, 18, 37) == 36 and pow(109, 12, 37) != 1
    assert 108 % 4 == 0 and 54 % 4 == 2
    assert 36 % 4 == 0 and 18 % 4 == 2


def verify_extra_successors(factor_counts):
    # For q^e with v2(e)=s, q^(2^s)+1 divides that component's successor.
    cases = {
        (37, 0): (19,),
        (37, 2): (89, 10529),
        (37, 3): (17,),
        (109, 2): (41,),
        (109, 3): (17, 97),
        (109, 4): (1601,),
    }
    for (q, s), primes in cases.items():
        for p in primes:
            assert factor_counts(p) == {p: 1}
            assert pow(q, 1 << s, p) == p - 1
            assert not avoids_reserved(p)


def check_simple_exists(primes_below):
    # Spend two of the twelve cost units on the mandatory repeated bases.
    # Among the other powers allow even multiple choices from the same
    # base, but every chosen numerical component must be distinct.
    limit = 101**2
    candidates = []
    for p in primes_below(102):
        if p in RESERVED or p in BASES:
            continue
        w = p*p
        while w <= limit:
            if w > SMALL_SIMPLE_LIMIT and avoids_reserved(w):
                candidates.append(w)
            w *= p
    smallest = sorted(candidates)[:COST - len(BASES)]
    assert len(smallest) == 10
    upper = Fraction(37**3 + 1, 37**3) * Fraction(109**4 + 1, 109**4)
    assert upper * prod(Fraction(w + 1, w) for w in smallest) < TARGET


def check_least_component(primes_below, factor_counts):
    """Bound the first component after reserving a mandatory 109 supplier."""
    for minimum, cost_one in ((7411, False), (13297, True)):
        for w in range(SMALL_SIMPLE_LIMIT + 1, minimum, 2):
            if (w + 1) % 109 or not avoids_reserved(w) or (cost_one and twos(w + 1) != 1):
                continue
            bases = factor_counts(w)
            assert len(bases) != 1 or next(iter(bases)) in RESERVED

    cutoff = 2000
    atoms = []
    for p in primes_below(cutoff + 1):
        if p in RESERVED or p in BASES:
            continue
        w = p
        while w <= cutoff:
            if w > SMALL_SIMPLE_LIMIT and avoids_reserved(w):
                atoms.append(w)
            w *= p

    @cache
    def tail(first, width):
        if width < 0:
            return Fraction(0)
        allowed = [w for w in atoms if w >= first]
        # Replace any larger component by a distinct, cheaper allowed atom.
        assert sum(twos(w + 1) == 1 for w in allowed) >= width
        best = [Fraction(1)] * (width + 1)
        for w in allowed:
            cost = twos(w + 1)
            for spent in range(width, cost - 1, -1):
                best[spent] = max(best[spent], best[spent - cost] * Fraction(w + 1, w))
        return best[width]

    seed_upper = Fraction(37**3 + 1, 37**3) * Fraction(109**4 + 1, 109**4)
    head_limit = 421
    supplier_one = Fraction(13298, 13297)
    supplier_other = Fraction(7412, 7411)
    assert seed_upper * max(
        supplier_one * tail(head_limit + 1, 9), supplier_other * tail(head_limit + 1, 8)
    ) < TARGET

    survivors = []
    for first in sorted(w for w in atoms if w <= head_limit):
        forced = {}
        for p, exponent in factor_counts(first + 1).items():
            if p == 2 or p in BASES:
                continue
            w = p**exponent
            while w <= first or not avoids_reserved(w):
                w *= p
            forced[p] = w
        forced_upper = prod(Fraction(w + 1, w) for w in forced.values())
        width = 10 - twos(first + 1) - len(forced)
        cases = [
            forced_upper * supplier_one * tail(first + 1, width - 1),
            forced_upper * supplier_other * tail(first + 1, width - 2),
        ]
        for w in forced.values():
            # A forced component may itself be the supplier.
            supplier = max(w, 7411)
            cases.append(forced_upper / Fraction(w + 1, w)
                         * Fraction(supplier + 1, supplier) * tail(first + 1, width))
        if seed_upper * Fraction(first + 1, first) * max(cases) >= TARGET:
            survivors.append(first)

    assert survivors == [
        67, 73, 121, 127, 151, 157, 163, 193, 211, 241, 271, 277, 283, 313, 331, 361, 373, 397
    ]
    print(f"The least residual component is among {len(survivors)} values from 67 to 397.")
    return tuple(survivors)


def check_first_additional_base(could_be_prime, factor_counts):
    # Terminal types using only 37 and 109 have odd dyadic cost. Two
    # compulsory repeated components leave at most ten simple cost units.
    costs = range(1, COST - 1, 2)
    special = (73, 127)
    known_terminal_tails = sum(
        Fraction(2, p - 1)
        for t, u, v in product(costs, range(5), range(5))
        if (p := (1 << t) * 37**u * 109**v - 1) > SMALL_SIMPLE_LIMIT
        and p not in special and p not in BASES and could_be_prime(p)
    )
    known_terminal_tails += (
        3 * sum(Fraction(1, 1 << t) for t in costs)
        * (Fraction(1, 37**5) + Fraction(1, 109**5))
        * Fraction(37, 36) * Fraction(109, 108)
    )
    common = Fraction(1, 37**3) + Fraction(1, 109**4) + known_terminal_tails

    assert Fraction(74, 73) * Fraction(128, 127) > TARGET
    for p, shifts in ((73, (1, 3, 5)), (127, (1,))):
        for shift in shifts:
            assert len(factor_counts((p << shift) - 1)) > 1

    def additional_bound(count):
        limit = SMALL_BASE_LIMIT
        geometric = Fraction(limit, limit - 1)**count - 1
        terminal_tail = Fraction(2 * limit, limit - 1) * Fraction(37, 36) * Fraction(109, 108)
        return terminal_tail * geometric + Fraction(count, limit**2)

    deficit = TARGET - 1
    lower_log = deficit - deficit**2 / 2
    assert common + additional_bound(10) < lower_log
    assert common + Fraction(1, 73) + Fraction(2, 2 * 73 * 37 - 2) + additional_bound(9) < lower_log
    assert common + Fraction(1, 127) + Fraction(2, 8 * 127 - 2) + additional_bound(9) < lower_log


@cache
def smooth_parts(limit, bases):
    values = [1] if limit >= 1 else []
    for p in bases:
        extra = []
        power = p
        while power <= limit:
            extra.extend(value * power for value in values if value * power <= limit)
            power *= p
        values += extra
    return tuple(values)


def forest_interval(bases, lower, upper, cost, required, is_possible_simple, simple_prefix=()):
    """Test a closed abundance interval in an overestimate of the simple forest."""
    if upper < 1:
        return 0, False
    stack = [(SMALL_SIMPLE_LIMIT, Fraction(1), (), cost, frozenset(required))]
    if simple_prefix:
        abundance = prod(Fraction(p + 1, p) for p in simple_prefix)
        cost -= sum(twos(p + 1) for p in simple_prefix)
        if abundance > upper or cost < 0:
            return 0, False
        stack = [(simple_prefix[-1], abundance, simple_prefix, cost, frozenset(required) - set(simple_prefix))]
    checked = 0
    while stack:
        last, abundance, roots, left, pending = stack.pop()
        checked += 1
        if abundance >= lower and not pending:
            return checked, True
        if not left or abundance >= upper or sum(twos(p + 1) for p in pending) > left:
            continue

        threshold = abundance / (upper - abundance)
        cutoff = max(last, (threshold.numerator - 1) // threshold.denominator)
        if abundance < lower:
            horizon = int(Fraction(2 * (len(roots) + left)) / (1 - abundance / lower)) + 1
            if pending:
                horizon = min(horizon, min(pending))
        else:
            horizon = min(pending)
        if horizon <= cutoff:
            continue

        available = tuple(p for p in roots if p not in required)
        for size in range(len(available) + 1):
            for children in combinations(available, size):
                odd_children = prod(children)
                for t in range(1, left + 1):
                    step = odd_children << t
                    limit = (horizon + 1) // step
                    if limit * step <= cutoff + 1:
                        continue
                    for part in smooth_parts(limit, bases):
                        p = step * part - 1
                        if p <= cutoff or p in bases or not is_possible_simple(p):
                            continue
                        larger = abundance * Fraction(p + 1, p)
                        if larger <= upper:
                            new_roots = tuple(q for q in roots if q not in children) + (p,)
                            stack.append((p, larger, new_roots, left - t, pending - {p}))
    return checked, False


def exponent_ranges(base):
    power = base * base
    while True:
        if avoids_reserved(power):
            fixed = power <= FIXED_POWER_LIMIT
            yield power, fixed
            if not fixed:
                return
        power *= base


def bounds_for_band(bases, powers, loss, factor_counts):
    lower, upper = TARGET / loss, TARGET
    cost = COST
    required = Counter()
    for power, fixed in powers:
        factor = Fraction(power + 1, power)
        lower /= factor
        cost -= twos(power + 1) if fixed else 1
        if fixed:
            upper /= factor
            required.update({
                p: exponent for p, exponent in factor_counts(power + 1).items()
                if p != 2 and p not in bases
            })
    if any(exponent != 1 for exponent in required.values()):
        return None
    return lower, upper, cost, required.keys()


def check_second_additional_base(primes_below, could_be_prime, factor_counts):
    # Removing a simple supplier of a large repeated base, and its simple
    # ancestors, removes only primes at least 2*limit-1.
    limit = SECOND_BASE_LIMIT
    loss = Fraction(2 * limit, 2 * limit - 1)**9 * (1 + Fraction(1, limit**2))**9
    assert (FIXED_POWER_LIMIT + 1) // 2 < limit

    @cache
    def allowed(p):
        return p > SMALL_SIMPLE_LIMIT and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

    candidates = []
    coarse_states = band_states = 0
    for r in primes_below(SMALL_BASE_LIMIT):
        if r in RESERVED or r in BASES:
            continue
        bases = (*BASES, r)
        ranges = [tuple(exponent_ranges(p)) for p in bases]
        largest_repeated = prod(Fraction(w + 1, w) for w, _ in (entries[0] for entries in ranges))
        checked, possible = forest_interval(bases, TARGET / (loss * largest_repeated), TARGET, 9, set(), allowed)
        coarse_states += checked
        if not possible:
            continue

        candidates.append(r)
        for powers in product(*ranges):
            bounds = bounds_for_band(bases, powers, loss, factor_counts)
            if bounds is None:
                continue
            lower, upper, cost, required = bounds
            if any(not allowed(p) for p in required):
                continue
            checked, possible = forest_interval(bases, lower, upper, cost, required, allowed)
            band_states += checked
            assert not possible, (r, powers)

    assert candidates == [11, 17, 19, 137, 173, 271, 307, 331]
    print(f"Checked {coarse_states:,} coarse states and {band_states:,} exponent-band states.")


def check_extra_bases_after_121(could_be_prime, factor_counts):
    """Rule out small repeated supports when the least component is 121."""
    verify_extra_successors(factor_counts)
    assert 121 == 11**2 and 121 + 1 == 2 * 61 and 61 < 121
    # With repeated bases 11, 37, 61 and 109 only, the forced successor
    # factors at low exponent valuations exclude e37 < 16 and e109 < 32.
    assert factor_counts(61**2 + 1) == {2: 1, 1861: 1}
    assert (1861 + 1) % 7 == 0 and (61**3 + 1) % 7 == 0
    target = TARGET / Fraction(122, 121)
    repeated = (37**16, 61**4, 109**32)
    lower = target / prod(Fraction(w + 1, w) for w in repeated)
    assert Fraction(138, 137) > target

    def allowed(p):
        return p > 137 and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

    checked, possible = forest_interval((11, 37, 61, 109), lower, target, 8, set(), allowed)
    assert not possible
    print(f"A least component of 121 requires at least five repeated bases ({checked} simple-forest states).")

    # The second component 277 is simple and forces a repeated 139.
    # If there were exactly five repeated bases, the same exponent bounds
    # at 37, 61 and 109 would hold, since 139 is none of the forced bases.
    assert factor_counts(277) == {277: 1} and factor_counts(278) == {2: 1, 139: 1} and 139 < 277
    lower_at_277 = lower / Fraction(139**2 + 1, 139**2)
    checked, possible = forest_interval((11, 37, 61, 109, 139), lower_at_277, target, 7, set(), allowed,
                                        simple_prefix=(277,))
    assert not possible
    print(f"The prefix (121, 277) requires at least six repeated bases ({checked} simple-forest states).")

    # The second component 157 or 193 forces a fifth repeated base, 79 or
    # 97. With exactly five bases the new exponent must be at least four.
    assert factor_counts(79**2 + 1) == {2: 1, 3121: 1} and (3121 + 1) % 7 == 0
    assert 79 % 5 == 4 and (97**2 + 1) % 5 == 0 and (97**3 + 1) % 7 == 0
    reserved_product = prod(RESERVED)
    for second, base in ((157, 79), (193, 97)):
        assert factor_counts(second) == {second: 1}
        assert factor_counts(second + 1) == {2: 1, base: 1} and base < second
        for source in (37, 61, base):
            assert not any(pow(source, exponent, 109) == 108
                           and avoids_reserved(pow(source, exponent, reserved_product))
                           and (source != 79 or exponent % 4 == 0)
                           for exponent in range(108))

        # All 31 remaining returns to 109 come from at most seven simple
        # vertices. Remove one of valuation >=5 and its simple ancestors.
        horizon = 2 * 109**5 - 1
        repeated_upper = Fraction(base**4 + 1, base**4)
        checked = 0
        for removed in range(1, 7):
            loss = Fraction(horizon + 1, horizon)**removed
            scans, possible = forest_interval((11, 37, 61, 109, base), lower / (repeated_upper * loss),
                                               target, 7 - removed, set(), allowed, simple_prefix=(second,))
            checked += scans
            assert not possible, (second, removed)
        print(f"The prefix (121, {second}) requires at least six repeated bases "
              f"({checked} simple-forest states).")

    # The third-component replay leaves these seven starts after 121, 241.
    # At 361 the new repeated 19 forces another repeated base, since
    # 181 cannot occur as a simple component between 121 and 241.
    assert 361 == 19**2 and factor_counts(362) == {2: 1, 181: 1} and 121 < 181 < 241
    assert factor_counts(241) == {241: 1} and factor_counts(242) == {2: 1, 11: 2}
    checked = 0
    for third, base, exponent in ((397, 199, 1), (421, 211, 1), (457, 229, 1), (577, 17, 2),
                                  (613, 307, 1), (661, 331, 1)):
        assert factor_counts(third) == {third: 1}
        assert factor_counts(third + 1) == {2: 1, base: exponent} and base < third
        power = base**2
        while power <= third or not avoids_reserved(power) or (power + 1) % 11 == 0:
            power *= base
        # Only the support containing 17 permits a lower exponent at 37.
        repeated_powers = (37**(8 if base == 17 else 16), 61**4, 109**32, power)
        repeated_upper = prod(Fraction(w + 1, w) for w in repeated_powers)

        def permits_no_return_to_11(p):
            return allowed(p) and (p + 1) % 11 != 0

        scans, possible = forest_interval((11, 37, 61, 109, base), target / repeated_upper, target, 7,
                                           set(), permits_no_return_to_11, simple_prefix=(241, third))
        checked += scans
        assert not possible, third
    print(f"The prefix (121, 241) requires at least six repeated bases "
          f"({checked} simple-forest states and the third-component replay).")


def verify_supply_after_121():
    reserved_product = prod(RESERVED)
    for base in BASES:
        for destination in (11, 61):
            period = lcm(12, destination - 1)
            assert not any(pow(base, exponent, destination) == destination - 1
                           and avoids_reserved(pow(base, exponent, reserved_product))
                           for exponent in range(period))
    assert pow(61, 5, 11) == 10 and pow(61, 2, 11) != 1
    assert (61**5 + 1) % 121 != 0
    assert [b for b in range(6) if pow(61, b, 7) == 6] == [3]


def check_seventh_base_after_121_157(could_be_prime, factor_counts):
    """Use the surviving segmented triples to rule out exactly six bases."""
    # Each entry gives a prime dividing base^(2^valuation)+1. These
    # factors cannot be supplied in the indicated exponent phases.
    forced = {
        61: (31, 1861, 6922921, 17),
        79: (5, 3121, 41, 17, 1021793),
        547: (137, 5, 41),
        601: (7, 313, 41),
        661: (331, 218461, 17),
    }
    for base, factors in forced.items():
        for valuation, prime in enumerate(factors):
            assert factor_counts(prime) == {prime: 1}
            assert pow(base, 1 << valuation, prime) == prime - 1
    for prime, successor_factor in ((1861, 7), (3121, 7), (1021793, 3), (6922921, 93553),
                                    (93553, 29), (218461, 19)):
        assert factor_counts(successor_factor) == {successor_factor: 1}
        assert (prime + 1) % successor_factor == 0

    target = TARGET / Fraction(122, 121)
    reserved_product = prod(RESERVED)
    horizon = 2 * 109**8 - 1
    checked = 0
    for third, base in ((1093, 547), (1153, 577), (1201, 601), (1213, 607), (1237, 619),
                        (1321, 661), (1621, 811), (1753, 877)):
        assert factor_counts(third) == {third: 1} and factor_counts(third + 1) == {2: 1, base: 1}
        assert 157 < base < third
        # With exactly six repeated bases, the support is fixed. The
        # listed phases either introduce a forbidden prime or force a
        # seventh repeated base, sometimes through a simple successor.
        power = base**(8 if base in (547, 601, 661) else 2)
        while power <= third or not avoids_reserved(power):
            power *= base
        repeated_upper = prod(Fraction(w + 1, w) for w in (37**16, 61**16, 79**32, 109**32, power))
        assert not any(pow(base, exponent, 109) == 108
                       and avoids_reserved(pow(base, exponent, reserved_product))
                       and (base != 601 or exponent % 4 != 2)
                       for exponent in range(108))

        def allowed(p):
            return p > third and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

        # At most four simple vertices beyond the two fixed terminals must
        # supply at least 31 copies of 109. Delete a large supplier and its
        # ancestors as in the five-base exclusion.
        for removed in range(1, 5):
            loss = Fraction(horizon + 1, horizon)**removed
            scans, possible = forest_interval((11, 37, 61, 79, 109, base), target / (repeated_upper * loss),
                                               target, 6 - removed, set(), allowed, simple_prefix=(157, third))
            checked += scans
            assert not possible, (third, removed)
    print(f"The prefix (121, 157) requires at least seven repeated bases "
          f"({checked} simple-forest states and the segmented replay).")


def check_eighth_base_after_121_157(could_be_prime, factor_counts):
    """Exclude exactly seven repeated bases on six remaining fourths."""
    assert factor_counts(1321) == {1321: 1} and factor_counts(1322) == {2: 1, 661: 1}
    assert factor_counts(1237) == {1237: 1} and factor_counts(1238) == {2: 1, 619: 1}
    assert factor_counts(1153) == {1153: 1} and factor_counts(1154) == {2: 1, 577: 1}
    assert factor_counts(1213) == {1213: 1} and factor_counts(1214) == {2: 1, 607: 1}
    assert factor_counts(6241) == {79: 2} and factor_counts(6242) == {2: 1, 3121: 1}
    # Valuations 0, 1 and 2 at 3061 force new bases through these
    # successors. At 3121 the odd phase supplies the reserved prime 7.
    for base, valuation, prime in ((3061, 0, 1531), (3061, 1, 76801), (3061, 2, 41),
                                   (3121, 1, 101), (3121, 2, 23833), (4447, 0, 139),
                                   (577, 0, 17), (577, 2, 41), (9319, 1, 43421881), (9319, 2, 9985057),
                                   (607, 0, 19), (5179, 2, 353)):
        assert factor_counts(prime) == {prime: 1}
        assert pow(base, 1 << valuation, prime) == prime - 1
    assert (3121 + 1) % 7 == 0
    assert factor_counts(3491) == {3491: 1} and (76801 + 1) % 3491 == 0
    assert (23833 + 1) % 17 == 0 and 101 < 121 and 1321 < 1531 < 3491 < 6121
    assert 121 < 139 < 157 and (4447**2 + 1) % 5 == 0
    assert (619 + 1) % 5 == 0 and (619**2 + 1) % 13 == 0
    assert (577**2 + 1) % 5 == 0 and (9319 + 1) % 5 == 0
    assert (43421881 + 1) % 7 == 0 and (9985057 + 1) % 41 == 0
    assert (607**2 + 1) % 5 == 0 and (5179 + 1) % 5 == 0 and (5179**2 + 1) % 13 == 0
    assert 157 < 353 < 1213

    reserved_product = prod(RESERVED)
    cases = ((1321, 661, 8, 6121, 3061, 8), (1321, 661, 8, 6133, 3067, 2),
             (1321, 661, 8, 6241, 3121, 8), (1237, 619, 4, 8893, 4447, 4),
             (1153, 577, 8, 18637, 9319, 8), (1213, 607, 4, 10357, 5179, 8))
    for third, source, source_minimum, fourth, extra, minimum in cases:
        assert factor_counts(fourth + 1) == {2: 1, extra: 1} and third < extra < fourth
        if fourth != 6241:
            assert factor_counts(fourth) == {fourth: 1}
        # With exactly seven repeats the support is 11, 37, 61, 79, 109,
        # the two indicated bases. Forced low-valuation witnesses used
        # in the six-base test remain unavailable as
        # repeated bases. This also applies to 79 unless 79² is fixed.
        upper = TARGET / Fraction(122, 121)
        powers = [37**16, 61**16, 109**32, source**source_minimum, extra**minimum]
        if fourth == 6241:
            upper /= Fraction(6242, 6241)
            prefix = (157, third)
        else:
            powers.append(79**32)
            prefix = (157, third, fourth)
        repeated_upper = prod(Fraction(w + 1, w) for w in powers)
        for base, step in ((37, 1), (61, 1), (source, 1), (extra, minimum if extra in (3121, 4447) else 1)):
            period = lcm(step, 108)
            assert not any(pow(base, exponent, 109) == 108
                           and avoids_reserved(pow(base, exponent, reserved_product))
                           for exponent in range(0, period, step))
        assert all(pow(79, exponent, 109) != 108 for exponent in range(0, lcm(32, 108), 32))
        assert 6242 % 109 and all((p + 1) % 109 for p in prefix)

        def allowed(p):
            return p > fourth and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

        # All 31 required copies of 109 are supplied after the fixed
        # prefix. There is a large simple supplier among at most three
        # remaining simple vertices, or at most two for a simple fourth.
        slots = 3 if fourth == 6241 else 2
        horizon = 2 * 109**((31 + slots - 1) // slots) - 1
        checked = 0
        for removed in range(1, slots + 1):
            loss = Fraction(horizon + 1, horizon)**removed
            states, possible = forest_interval((11, 37, 61, 79, 109, source, extra),
                                               upper / (repeated_upper * loss), upper, 5 - removed,
                                               set(), allowed, simple_prefix=prefix)
            assert not possible, (fourth, removed)
            checked += states
        print(f"The prefix (121, 157, {third}, {fourth}) requires at least eight repeated bases "
              f"({checked} simple-forest states).")


def check_ninth_base_after_121_157(could_be_prime, factor_counts, primes_below):
    """Exclude exactly eight repeated bases on the two indicated fourths."""
    bound = 100_000_000
    prime = 109
    modulus = prime
    roots = list(range(1, prime))
    for _ in range(5):
        larger_modulus = modulus * prime
        roots = [root + offset * modulus for root in roots for offset in range(prime)
                 if pow(root + offset * modulus, prime - 1, larger_modulus) == 1]
        modulus = larger_modulus
    assert modulus > bound and [root for root in roots if root < bound] == [1]

    reserved_product = prod(RESERVED)
    assert factor_counts(79**4 + 1) == {2: 1, 41: 1, 433: 1, 1097: 1}
    assert 121 < 157 < 433 < 1097 < 1153
    assert pow(79, 8, 17) == 16 and pow(79, 8, 97) == 96
    assert factor_counts(109**4 + 1) == {2: 1, 41: 1, 1721441: 1}
    assert (1721441 + 1) % 3 == 0
    assert factor_counts(3121**2 + 1).keys() >= {101} and 101 < 121
    assert 3121 % prime != 1
    assert all(e % 4 == 2 for e in range(108) if pow(3121, e, prime) == prime - 1)

    for third, fourth, middle, late, late_minimum in (
            (1153, 18637, 577, 9319, 2), (1213, 10357, 607, 5179, 4)):
        prefix = (157, third, fourth)
        known_bases = (11, 37, 61, 79, 109, middle, late)
        known = {*known_bases, *prefix}
        assert factor_counts(third + 1) == {2: 1, middle: 1}
        assert factor_counts(fourth + 1) == {2: 1, late: 1}
        assert all(p % prime != 1 for p in known)
        assert all((p + 1) % prime for p in prefix)
        for base in (37, 61, middle, late):
            assert not any(pow(base, e, prime) == prime - 1
                           and avoids_reserved(pow(base, e, reserved_product)) for e in range(108))

        # Eight repeats and the three fixed simple vertices force twelve
        # components, all of cost one. There is exactly one unknown
        # repeated base and exactly one as yet unchosen simple prime.
        target = TARGET / Fraction(122, 121)

        def allowed(p):
            return p > fourth and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

        # For a base at least bound, all small forced-repeat exceptions
        # to these exponent floors are outside the support. Delete that
        # repeated component, and the remaining simple vertex if it
        # supplies the unknown base.
        middle_floor = 8 if middle == 577 else 4
        late_floor = 4 if late == 9319 else 8
        upper = prod(Fraction(w + 1, w) for w in
                     (37**16, 61**5, 79**16, 109**32, middle**middle_floor, late**late_floor))
        checked = 0
        for removed in (0, 1):
            loss = Fraction(bound**2 + 1, bound**2) * Fraction(2 * bound, 2 * bound - 1)**removed
            states, possible = forest_interval(known_bases, target / (upper * loss), target,
                                               4 - removed, set(), allowed, simple_prefix=prefix)
            checked += states
            assert not possible, (third, removed)

        # A repeated supplier can send at most five baseline copies of
        # 109 and at most one more from its exponent: each amplified
        # copy forces a new primitive prime congruent to 1 modulo 109.
        # No known base is 1 modulo 109. The unknown repeated supplier
        # cannot supply its own base. If 79 supplies 109 instead, the
        # unknown base is 3121, also not 1 modulo 109. In either case
        # only the extra simple can absorb a primitive prime.
        # 79 and the extra repeated base cannot both supply 109: for
        # 79 to do so requires the extra base 3121, which cannot send
        # 109 without forcing the absent repeated base 101.
        assert 79 % 5 == 4 and factor_counts(79**2 + 1) == {2: 1, 3121: 1}
        assert all(e % 4 == 2 for e in range(108) if pow(79, e, prime) == prime - 1)
        # The phases at 109 that would lower its exponent below 16
        # need two extra repeated bases, so at least 15 copies are
        # needed internally. The lone simple supplier gives at least 9.
        horizon = 2 * prime**9 - 1
        prefix_factor = prod(Fraction(w + 1, w) for w in prefix)
        remaining = target / prefix_factor
        least = int(1 / (remaining - 1)) + 1
        assert max(37**4, 61**4, 79**2, middle**2) < least
        if late == 5179:
            assert (late + 1) % 5 == 0 and (late**2 + 1) % 13 == 0
        repeated_upper = prod(Fraction(w + 1, w) for w in
                              (37**5, 61**5, 79**6, 109**16, middle**3, late**late_minimum))
        ratio = remaining / (Fraction(horizon + 1, horizon) * repeated_upper)
        assert ratio > 1
        greatest = int(1 / (ratio - 1))
        assert greatest + 1 < horizon
        # Any factor of this candidate's successor must already be a
        # known base, since the lone simple is larger than the successor.
        tested = 0
        for base in primes_below(isqrt(greatest) + 1):
            if base in known or base in RESERVED:
                continue
            power = base * base
            while power < least:
                power *= base
            while power <= greatest:
                if twos(power + 1) == 1 and avoids_reserved(power):
                    tested += 1
                    assert not factor_counts(power + 1).keys() <= known | {2}, (third, power)
                power *= base
        print(f"The prefix (121, 157, {third}, {fourth}) requires at least nine repeated bases "
              f"({checked} simple-forest states and {tested} prime powers).")


def check_seventh_base_after_121_241_361(could_be_prime, factor_counts):
    """Exclude exactly six repeated bases for the third component 361."""
    assert 121 == 11**2 and 122 == 2 * 61
    assert factor_counts(241) == {241: 1} and factor_counts(242) == {2: 1, 11: 2}
    assert 361 == 19**2 and factor_counts(362) == {2: 1, 181: 1} and 121 < 181 < 241
    # The six bases would be 11, 19, 37, 61, 109, 181. These forced
    # successors supplement the low-valuation checks already run above.
    assert 37**3 + 1 == 2 * 19 * 31 * 43
    assert (181 + 1) % 7 == 0
    assert factor_counts(181**2 + 1) == {2: 1, 16381: 1}
    assert factor_counts(16382) == {2: 1, 8191: 1} and twos(8192) > COST
    for valuation, prime in ((2, 1777), (3, 17)):
        assert factor_counts(prime) == {prime: 1}
        assert pow(181, 1 << valuation, prime) == prime - 1
        assert not avoids_reserved(prime)

    # At least 31 copies of 109 are needed internally. None of the
    # repeated components can provide any in its admissible phase.
    reserved_product = prod(RESERVED)
    for base, step in ((37, 1), (61, 1), (181, 16)):
        period = lcm(step, 108, 12)
        assert not any(pow(base, exponent, 109) == 108
                       and avoids_reserved(pow(base, exponent, reserved_product))
                       for exponent in range(0, period, step))
    assert 122 % 109 and 362 % 109

    target = TARGET / (Fraction(122, 121) * Fraction(362, 361))
    repeated_powers = (37**5, 61**4, 109**32, 181**16)
    repeated_upper = prod(Fraction(w + 1, w) for w in repeated_powers)
    horizon = 2 * 109**6 - 1

    def allowed(p):
        return p > 361 and p % 3 == 1 and (p + 1) % 11 != 0 and avoids_reserved(p) and could_be_prime(p)

    # Remove a simple supplier of at least six copies of 109 and its
    # simple ancestors. The fixed terminal 241 remains in the forest.
    checked = 0
    for removed in range(1, 6):
        loss = Fraction(horizon + 1, horizon)**removed
        scans, possible = forest_interval((19, 37, 61, 109, 181), target / (repeated_upper * loss),
                                           target, 6 - removed, set(), allowed, simple_prefix=(241,))
        checked += scans
        assert not possible, removed
    print(f"The prefix (121, 241, 361) requires at least seven repeated bases ({checked} simple-forest states).")


def check_fifth_base_after_67(could_be_prime, factor_counts):
    """Use the surviving second components to exclude exactly four repeated bases."""
    verify_extra_successors(factor_counts)
    assert factor_counts(68) == {2: 2, 17: 1}
    assert 17 % 3 == 2 and pow(17, 2, 5) == 4
    assert factor_counts(17**4 + 1) == {2: 1, 41761: 1} and (41761 + 1) % 7 == 0
    assert factor_counts(1681) == {41: 2} and factor_counts(1682) == {2: 1, 29: 2}
    assert 17 < 67 and 29 < 67
    assert 11 % 3 == 2 and factor_counts(11**2 + 1) == {2: 1, 61: 1} and 61 < 67
    assert factor_counts(11**4 + 1) == {2: 1, 7321: 1} and (7321 + 1) % 7 == 0
    reserved_product = prod(RESERVED)

    def allowed(p):
        return p % 3 == 1 and gcd(p * (p + 1), reserved_product) == 1 and could_be_prime(p)

    checked = 0
    for second in (1531, 1597, 1621, 1627, 1657, 1723, 1753, 1801, 1873, 1933, 2017):
        assert factor_counts(second) == {second: 1}
        extra = set(factor_counts(second + 1)) - {2, 17, 37, 109}
        base, = extra
        assert base < second and base not in {19, 67, 89, 10529, 41, 97, 1601, 41761}
        power = base**(8 if base == 11 else 2)
        while power <= second or not avoids_reserved(power):
            power *= base
        # If there were exactly four repeated bases, the support would be
        # 17, 37, 109 and base. The forbidden phases and forced successors
        # give the following bounds on the first three exponents.
        repeated_upper = prod(Fraction(w + 1, w) for w in (17**8, 37**8, 109**32, power))
        states, possible = forest_interval((17, 37, 109, base), TARGET / repeated_upper, TARGET, 8,
                                           set(), allowed, simple_prefix=(67, second))
        checked += states
        assert not possible, second
    print(f"A least component of 67 requires at least five repeated bases ({checked} simple-forest states).")


def check_fifth_base_after_73_1297(could_be_prime, factor_counts):
    assert factor_counts(74) == {2: 1, 37: 1}
    assert factor_counts(1297) == {1297: 1} and factor_counts(1298) == {2: 1, 11: 1, 59: 1}
    assert 11 < 73 and 59 < 73 and 11 % 3 == 59 % 3 == 2
    assert factor_counts(11**2 + 1) == {2: 1, 61: 1} and 61 < 73
    assert factor_counts(11**4 + 1) == {2: 1, 7321: 1} and (7321 + 1) % 7 == 0
    assert factor_counts(59**2 + 1) == {2: 1, 1741: 1} and (1741 + 1) % 13 == 0
    assert pow(59, 4, 17) == 16 and 17 < 73
    verify_extra_successors(factor_counts)
    # Exactly four repeated bases would fix the support below. The
    # low exponent phases at 11 and 59 force reserved or extra bases.
    repeated = (11**8, 37**16, 59**8, 109**32)
    upper = prod(Fraction(w + 1, w) for w in repeated)

    def allowed(p):
        return p > 1297 and p % 3 == 1 and avoids_reserved(p) and could_be_prime(p)

    states, possible = forest_interval((11, 37, 59, 109), TARGET / upper, TARGET, 8,
                                       set(), allowed, simple_prefix=(73, 1297))
    assert not possible
    print(f"The prefix (73, 1297) requires at least five repeated bases ({states} simple-forest states).")


def main():
    directory = Path(__file__).parent
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    pure = run_path(str(directory / "erdos1052-pure-forest-gap.py"))
    gaps = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    assert COST == 12 and SMALL_SIMPLE_LIMIT == 64
    assert binary["binary_group"](18, TRANSFER, set()) == RESERVED
    verify_mandatory_exponents()
    verify_extra_successors(binary['factor_counts'])
    check_simple_exists(gaps['primes_below'])
    check_least_component(gaps['primes_below'], binary['factor_counts'])
    check_first_additional_base(pure["could_be_prime"], binary["factor_counts"])
    check_second_additional_base(gaps["primes_below"], pure["could_be_prime"], binary["factor_counts"])
    check_extra_bases_after_121(pure["could_be_prime"], binary["factor_counts"])
    verify_supply_after_121()
    check_seventh_base_after_121_157(pure["could_be_prime"], binary["factor_counts"])
    check_eighth_base_after_121_157(pure["could_be_prime"], binary["factor_counts"])
    check_ninth_base_after_121_157(pure["could_be_prime"], binary["factor_counts"], gaps["primes_below"])
    check_seventh_base_after_121_241_361(pure["could_be_prime"], binary["factor_counts"])
    check_fifth_base_after_67(pure["could_be_prime"], binary["factor_counts"])
    check_fifth_base_after_73_1297(pure["could_be_prime"], binary["factor_counts"])
    print("Any completion at D=4033 needs at least four repeated odd primes.")
    print("Beyond 37 and 109, one repeated base is below 15,000 and another is below 10^10.")


if __name__ == "__main__":
    main()
