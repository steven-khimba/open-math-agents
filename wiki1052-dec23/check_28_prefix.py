"""Exact a=28 prefix search. Apply support, character rank and exact extension tests."""

from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt, prod

from check_four_simple import character_vectors, primes, target
from check_twenty import SCALE, extend, small_rows, upper


@lru_cache(maxsize=None)
def odd_prime_divisors(value):
    factors = []
    while value % 2 == 0:
        value //= 2
    q = 3
    while q*q <= value:
        if value % q == 0:
            factors.append(q)
            while value % q == 0:
                value //= q
        q += 2
    if value > 1:
        factors.append(value)
    return tuple(factors)


def supported(value, allowed):
    for q in allowed:
        while value % q == 0:
            value //= q
    return value == 1


@lru_cache(maxsize=30000)
def has_level(p, allowed):
    """Necessary condition for p^e+1 with e>=2 and dyadic cost one."""
    if p % 4 == 1 and supported((p+1)//2, allowed):
        # If e is odd, use any odd prime divisor l of e. A primitive
        # factor of p^l+1 has order 2l, by Zsigmondy's theorem.
        for r in allowed:
            for l in odd_prime_divisors(r-1):
                if p % r != r-1 and pow(p, l, r) == r-1:
                    if l > 128 or supported((p**l+1)//2, allowed):
                        return True
    # If e is even, t is its exact power-of-two part. Every factor of
    # (p^t+1)/2 has order 2t. A large t is conservatively accepted.
    for r in allowed:
        t = 2
        while (r-1) % (2*t) == 0:
            if pow(p, t, r) == r-1:
                if t > 128 or supported((p**t+1)//2, allowed):
                    return True
            t *= 2
    return False


def zero_spare(chosen, counts, paid13):
    required = counts.keys() - chosen.keys()
    available = required | {p for p, power in chosen.items() if p**counts[p] < power}
    if not paid13:
        available.add(13)
    allowed = tuple(sorted(available))
    return all(has_level(p, allowed) for p in required)


def prefixes():
    roots = (17, 15790321)
    assert prod(roots) == 2**28+1
    assert all(p % q for p in roots for q in range(2, isqrt(p)+1))
    value = SCALE * target(28)
    low_goal = value.numerator // value.denominator
    high_goal = low_goal + 1
    cutoff = 10**5
    rows = small_rows(cutoff)

    def visit(i, chosen, counts, slots, low, high, paid5, paid13):
        free = slots - len(counts.keys() - chosen.keys())
        if free < 0 or low > high_goal:
            return
        if not slots:
            assert high < low_goal, chosen
            return
        if i == len(rows):
            bound = high
            for _ in range(slots):
                bound = upper(bound, cutoff)
            if bound >= low_goal:
                assert paid5 == 1
                yield chosen, counts, slots, low, high, paid13
            return

        remaining = slots
        seen = set()
        bound = high
        for x, p, _, inc in rows[i:]:
            if p in seen or p in chosen or p**counts[p] > x:
                continue
            if inc[5]+paid5 > 1 or inc[13]+paid13 > 1:
                continue
            if p not in counts:
                if not free:
                    continue
                free -= 1
            seen.add(p)
            remaining -= 1
            bound = upper(bound, x)
            if not remaining:
                break
        for _ in range(remaining):
            bound = upper(bound, cutoff)
        if bound < low_goal:
            return

        x, p, cost, inc = rows[i]
        if (p not in chosen and p**counts[p] <= x and cost <= slots
                and inc[5]+paid5 <= 1 and inc[13]+paid13 <= 1):
            new = counts + inc
            new.pop(5, None)
            new.pop(13, None)
            if all(q**new[q] <= chosen[q] for q in chosen):
                yield from visit(i+1, chosen | {p:x}, new, slots-cost,
                                 low+low//x, upper(high,x),
                                 paid5+inc[5], paid13+inc[13])
        yield from visit(i+1, chosen, counts, slots, low, high, paid5, paid13)

    yield from visit(0, {}, Counter(roots), 22, SCALE, SCALE, 0, 0)


@lru_cache(maxsize=None)
def small_period(q):
    odd = q-1
    while odd % 2 == 0:
        odd //= 2
    return pow(2, 24, odd) == 1 % odd


def character_groups(chosen, counts, paid13):
    support = counts.keys() | chosen.keys() | {3, 5, 7, 13}
    targets = tuple(sorted(q for q in support if small_period(q)))
    for p in counts.keys() - chosen.keys():
        forbidden = (3, 5, 7, 13) if paid13 else (3, 5, 7)
        odd_allowed = all((p+1) % q for q in forbidden)
        if p % 4 == 1 and odd_allowed:
            continue
        start = 4 if any((p*p+1) % q == 0 for q in forbidden) else 2
        masks = character_vectors(p, targets, support, start)
        if odd_allowed:
            odd = p+1
            while odd % 2 == 0:
                odd //= 2
            for q in support:
                while odd % q == 0:
                    odd //= q
            mask = sum(1 << i for i, q in enumerate(targets)
                       if pow(odd, (q-1)//2, q) == q-1)
            masks.add(mask)
        if 0 not in masks:
            yield masks


def fits_two(groups):
    """Can a binary vector space of dimension at most two meet every group?"""
    groups = sorted(groups, key=len)
    if len(groups) < 3:
        return True
    for x in groups[0]:
        for y in groups[1]:
            if x != y:
                if all(x in g or y in g or x^y in g for g in groups[2:]):
                    return True
                continue
            remaining = [g for g in groups if x not in g]
            if not remaining:
                return True
            for z in remaining[0]:
                if all(z in g or x^z in g for g in remaining):
                    return True
    return False


def one_spare(chosen, counts, paid13):
    common = None
    for masks in character_groups(chosen, counts, paid13):
        common = masks if common is None else common & masks
        if not common:
            return False
    return True


def smallest_power(p, chosen, counts, paid13, cutoff):
    """Lower bound for an unchosen base above cutoff."""
    x = p ** max(2, counts[p])
    while x <= cutoff:
        x *= p
    while x < 10**16:
        if (gcd(x+1, 105) == 1 and (x+1) % (13 if paid13 else 169)
                and all((x+1) % q or q**(counts[q]+1) <= power
                        for q, power in chosen.items())):
            break
        x *= p
    return x


@lru_cache(maxsize=1)
def small_bases():
    return primes(10000)


def can_reach(chosen, counts, slots, high, paid13, cutoff, goal):
    required = counts.keys() - chosen.keys()
    free = slots - len(required)
    if free < 0:
        return False
    for p in required:
        high = upper(high, smallest_power(p, chosen, counts, paid13, cutoff))
    if free:
        choices = sorted(smallest_power(p, chosen, counts, paid13, cutoff)
                         for p in small_bases() if p not in chosen and p not in counts)
        # No larger base can have a power below 10^8.
        for x in (choices + [10**8]*free)[:free]:
            high = upper(high, min(x, 10**8))
    return high >= goal


def largest_factor(value):
    largest = 1
    q = 2
    while q*q <= value:
        while value % q == 0:
            value //= q
            largest = q
        q += 1
    return max(largest, value)


@lru_cache(maxsize=1)
def medium_rows():
    return [(x, p, largest_factor(x+1)) for x, p, _, _ in small_rows(10**6)
            if 10**5 < x < 10**6 and gcd(x+1, 105) == 1 and (x+1) % 169]


def can_fit_outputs(chosen, counts, slots, high, paid13, goal, *, union=False):
    """Charge each new large successor base once, even when shared."""
    required = counts.keys() - chosen.keys()
    free = slots - len(required)
    for p in required:
        high = upper(high, smallest_power(p, chosen, counts, paid13, 10**5))
    groups = defaultdict(list)
    small = []
    medium_bases = {p for _, p, _ in medium_rows()}
    known = chosen.keys() | counts.keys() | {3, 5, 7, 13}
    for x, p, r in medium_rows():
        if p in chosen or p in counts or (paid13 and (x+1) % 13 == 0):
            continue
        if any((x+1) % q == 0 and q**(counts[q]+1) > power
               for q, power in chosen.items()):
            continue
        if union and r <= 1000:
            needed = set(odd_prime_divisors(x+1)) - medium_bases - known
            small.append((x, needed))
        else:
            groups[r if r > 1000 and r not in known else 0].append(x)

    # A place outside the selected groups can have power at least 10^6.
    best = [high]
    for _ in range(free):
        best.append(upper(best[-1], 10**6))
    for r, powers in groups.items():
        updated = best.copy()
        cost = int(r != 0)
        for used in range(free):
            value = upper(best[used], 10**6) if cost else best[used]
            for j, x in enumerate(powers[:free-used-cost], 1):
                value = upper(value, x)
                k = used+j+cost
                updated[k] = max(updated[k], value)
        best = updated
    def select(i, needed, powers):
        cost = len(needed) + len(powers)
        if cost > free:
            return False
        if i == len(small):
            value = best[free-cost]
            for _ in needed:
                value = upper(value, 10**6)
            for x in powers:
                value = upper(value, x)
            return value >= goal
        x, extra = small[i]
        return (select(i+1, needed | extra, powers+(x,))
                or select(i+1, needed, powers))

    return select(0, set(), ())


def fits_29(chosen, counts, slots, high, paid13, goal):
    # The prefix has fixed 17^2 but no 29^2. The odd exponents
    # at 29 overpay 3, so e=4 or e>=6. Omit further payments
    # of 29 in the second branch. The placeholder reserves the
    # base while admitting every single extra incoming payment.
    assert 29 not in chosen and counts[29] >= 1
    assert 29**4+1 == 2*353641
    assert all(353641 % q for q in range(2, isqrt(353641)+1))
    for degree in (4, 6):
        if degree == 4 and counts[29] > 4:
            continue
        needs = counts.copy()
        if degree == 4:
            needs[353641] += 1
        power = 29**degree
        reserved = chosen | {29: max(power, 29**(counts[29]+1))}
        bound = upper(high, power)
        if (can_reach(reserved, needs, slots-1, bound, paid13, 10**5, goal)
                and can_fit_outputs(reserved, needs, slots-1, bound, paid13, goal)):
            return True
    return False


def check_large_prime():
    """Pocklington certificates, with witness 2 at every step."""
    levels = (
        (479356698137282756177039, (1999, 110269, 117253567)),
        (539793100585212392505886021304004127, (479356698137282756177039,)),
        (10370473256229560952981482990365800156047441757484513,
         (539793100585212392505886021304004127,)),
    )
    proved = set()
    for p, factors in levels:
        for q in factors:
            if q not in proved:
                assert q < 10**9 and all(q % j for j in range(2, isqrt(q)+1))
        assert prod(factors)**2 > p and (p-1) % prod(factors) == 0
        assert pow(2, p-1, p) == 1
        assert all(gcd(pow(2, (p-1)//q, p)-1, p) == 1 for q in factors)
        proved.add(p)
    return levels[-1][0]


LARGE_ROOT = 15790321
ROOT_BLOCKS = {
    1: (1361, 5801),
    2: (41, 233, 257, 50778401),
    4: (65537, 514859953, 921208994271281),
    8: (17, 97, 113, 10370473256229560952981482990365800156047441757484513),
}


def check_root_blocks():
    large_prime = check_large_prime()
    for t, block in ROOT_BLOCKS.items():
        assert LARGE_ROOT**t+1 == 2*prod(block)
        for q in block:
            assert q == large_prime or all(q % r for r in range(3, isqrt(q)+1, 2))


def check_four_spares(chosen, counts, paid13):
    # The root is a required base. A specified t fixes one
    # divisor of its output; we omit its remaining payments.
    assert LARGE_ROOT in counts and LARGE_ROOT not in chosen
    for t, block in ROOT_BLOCKS.items():
        # Reserve the root, without imposing an upper limit on its
        # exponent. Only the mandatory first block is counted.
        fixed = chosen | {LARGE_ROOT: LARGE_ROOT**(counts[LARGE_ROOT]+1)}
        needs = counts.copy()
        needs.update(block)
        if any(q**needs[q] > chosen[q] for q in chosen):
            continue
        free = 4 - len(set(block) - counts.keys() - chosen.keys())
        assert 0 <= free <= 3
        if free == 0:
            assert not zero_spare(fixed, needs, paid13)
        elif free == 1:
            assert not one_spare(fixed, needs, paid13)
        elif free == 2:
            assert not fits_two(character_groups(fixed, needs, paid13))
        else:
            from check_28_support import feasible
            groups = tuple(tuple(sorted(g)) for g in character_groups(fixed, needs, paid13))
            assert not feasible((), groups, 3)
            feasible.cache_clear()


@lru_cache(maxsize=None)
def hits_large_root(q):
    """Does q divide the root's output at some power-of-two level >=16?"""
    t = 16
    while (q-1) % (2*t) == 0:
        if pow(LARGE_ROOT, t, q) == q-1:
            return True
        t *= 2
    return False


def fits_large_root(chosen, counts, slots, high, paid13, goal):
    # All divisors of the mandatory block are new. No medium
    # row can require the same base. Reserve one such place.
    possible = chosen.keys() | counts.keys() | {3, 5, 7, 13, 353641}
    for x, p, _ in medium_rows():
        possible.add(p)
        possible.update(odd_prime_divisors(x+1))
    assert not any(hits_large_root(q) for q in possible)
    assert not any(hits_large_root(q) for q in primes(1000))
    bound = upper(high, 10**6)
    return (can_fit_outputs(chosen, counts, slots-1, bound, paid13, goal, union=True)
            and fits_29(chosen, counts, slots-1, bound, paid13, goal))


def fits_large_rank(chosen, counts, paid13):
    from check_28_support import feasible
    support = chosen.keys() | counts.keys() | {3, 5, 7, 13}
    targets = tuple(sorted(q for q in support if small_period(q)))
    groups = list(character_groups(chosen, counts, paid13))
    root_group = character_vectors(LARGE_ROOT, targets, support, 16)
    if 0 not in root_group:
        groups.append(root_group)
    ordered = tuple(tuple(sorted(g)) for g in sorted(groups, key=len))
    result = feasible((), ordered, 4)
    feasible.cache_clear()
    return result


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check_root_blocks()
    histogram = Counter()
    supplier_counts = Counter()
    goal = int(SCALE * target(28))
    two_survivors = 0
    survivors = Counter()
    output_survivors = Counter()
    survivors29 = Counter()
    survivors_union = Counter()
    survivors_root = 0
    survivors_rank = 0
    one_survivors = 0
    for chosen, counts, slots, low, high, paid13 in prefixes():
        free = slots - len(counts.keys() - chosen.keys())
        histogram[free] += 1
        suppliers = [p for p, power in chosen.items() if (power+1) % 5 == 0]
        assert len(suppliers) == 1
        supplier = suppliers[0]
        assert supplier in (17, 23, 37) and chosen[supplier] == supplier**2
        supplier_counts[supplier] += 1
        if supplier == 17:
            assert chosen.get(11) == 121 and chosen.get(19) == 361
        finish = supplier != 17
        if not free:
            assert not zero_spare(chosen, counts, paid13), chosen
        if free == 1 and one_spare(chosen, counts, paid13):
            one_survivors += 1
            finish = True
        if free == 2 and fits_two(character_groups(chosen, counts, paid13)):
            two_survivors += 1
            finish = True
        if finish:
            extend(chosen, counts, slots, low, high, 10**5, paid13, goal)
        elif free >= 3 and can_reach(chosen, counts, slots, high, paid13, 10**5, goal):
            survivors[free] += 1
            if can_fit_outputs(chosen, counts, slots, high, paid13, goal):
                output_survivors[free] += 1
                if free == 3:
                    extend(chosen, counts, slots, low, high, 10**5, paid13, goal)
                elif fits_29(chosen, counts, slots, high, paid13, goal):
                    survivors29[bool(chosen.get(41))] += 1
                    if can_fit_outputs(chosen, counts, slots, high, paid13, goal, union=True):
                        survivors_union[free] += 1
                        if free == 4:
                            check_four_spares(chosen, counts, paid13)
                            if fits_large_root(chosen, counts, slots, high, paid13, goal):
                                survivors_root += 1
                                if fits_large_rank(chosen, counts, paid13):
                                    survivors_rank += 1
    assert supplier_counts == {17:36640, 23:10406, 37:152}
    assert (one_survivors, two_survivors) == (1, 174)
    assert sum(survivors.values()) == 2354
    assert sum(output_survivors.values()) == 1681
    assert output_survivors[3] == 646
    assert survivors29 == {True:966, False:11}
    assert sum(survivors_union.values()) == 902 and survivors_union[4] == 408
    assert survivors_root == 308 and survivors_rank == 200
    print('Remaining after high-root character rank:', sum(survivors_union.values())-408+survivors_rank)
    print('Remaining after reserving the large-root successor:', sum(survivors_union.values())-408+survivors_root)
    print('After admissible powers:', sorted(survivors.items()))
    print('After successor costs:', sorted(output_survivors.items()))
    print('Remaining after exact three-spare extension:', sum(output_survivors.values())-output_survivors[3])
    print('Remaining after the 29 split, with and without 41 squared:', survivors29)
    print('Remaining after union test:', sorted(survivors_union.items()), sum(survivors_union.values()))
    print('Prefixes by square supplier:', sorted(supplier_counts.items()))
    print('One-spare prefixes before extension:', one_survivors)
    print('Two-spare prefixes before extension:', two_survivors)
    print('Prefixes by spare places:', sorted(histogram.items()))
    print('All zero-spare prefixes excluded:', histogram[0])
