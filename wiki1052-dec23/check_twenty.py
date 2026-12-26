"""Exclude a=20 and a=24 with four simple odd primes by outward integer bounds."""

from collections import Counter
from math import gcd, isqrt, prod
from functools import lru_cache

from check_four_simple import primes, target

SCALE = 10**36


def upper(value, power):
    return value + (value + power - 1) // power


def output(power):
    odd = power + 1
    cost = 0
    while odd % 2 == 0:
        odd //= 2
        cost += 1
    return cost, odd


def small_rows(cutoff):
    rows = []
    for p in primes(isqrt(cutoff)):
        power = p**2
        while power <= cutoff:
            if gcd(power + 1, 21) == 1:
                cost, odd = output(power)
                counts = Counter()
                for q in range(5, isqrt(odd) + 1, 2):
                    while odd % q == 0:
                        counts[q] += 1
                        odd //= q
                if odd > 1:
                    counts[odd] += 1
                rows.append((power, p, cost, counts))
            power *= p
    return sorted(rows)


@lru_cache(maxsize=32)
def prime_list(limit):
    return primes(limit)


def minimum(p, counts, chosen, cutoff, free, ceiling):
    """Lower bound for a required power, with finite support when free=0."""
    x = p ** max(2, counts[p])
    while x <= cutoff:
        x *= p
    if not free:
        allowed = counts.keys() | chosen.keys() | {2, 13}
        while x < ceiling:
            y = x + 1
            for q in allowed:
                while y % q == 0:
                    y //= q
            if y == 1:
                break
            x *= p
    return x


def extend(chosen, counts, slots, low, high, cutoff, paid13, goal,
           upper_goal=None, ceiling=10**16):
    """Enumerate the least remaining power after 5 is supplied."""
    required = counts.keys() - chosen.keys()
    free = slots - len(required)
    if free < 0 or low > (goal + 1 if upper_goal is None else upper_goal):
        return
    assert high < goal, (chosen, counts, slots)
    if not slots:
        return
    bound = high
    for _ in range(free):
        bound = upper(bound, cutoff)
    powers = {}
    for p in required:
        x = minimum(p, counts, chosen, cutoff, free, ceiling)
        powers[p] = x
        bound = upper(bound, x)
    if bound < goal:
        return
    limit = slots * goal // (goal - high)
    if upper_goal is not None:
        assert limit < ceiling
    if limit <= cutoff:
        return
    if free:
        for p in prime_list(1 << isqrt(limit).bit_length()):
            if p * p > limit:
                break
            if p not in chosen and p not in counts:
                x = p * p
                while x <= cutoff:
                    x *= p
                powers[p] = x
    for p, x in powers.items():
        while x <= limit:
            if gcd(x + 1, 105) == 1 and (x + 1) % (13 if paid13 else 169):
                cost, odd = output(x)
                spare = free - (p not in counts) - (cost - 1)
                if spare >= 0:
                    supply = int(odd % 13 == 0)
                    if supply:
                        odd //= 13
                    new = counts.copy()
                    for q in counts.keys() | chosen.keys():
                        while odd % q == 0:
                            new[q] += 1
                            odd //= q
                        if q in chosen and q ** new[q] > chosen[q]:
                            break
                    else:
                        while odd > 1 and spare:
                            q = next(
                                (
                                    r
                                    for r in range(11, isqrt(odd) + 1, 2)
                                    if odd % r == 0
                                ),
                                odd,
                            )
                            while odd % q == 0:
                                new[q] += 1
                                odd //= q
                            spare -= 1
                        if odd == 1:
                            extend(
                                chosen | {p: x},
                                new,
                                slots - cost,
                                low + low // x,
                                upper(high, x),
                                x,
                                paid13 + supply,
                                goal,
                                upper_goal,
                                ceiling,
                            )
            x *= p


def check(a, roots, cutoff):
    assert 2**a + 1 == prod(roots)
    assert all(p % q for p in roots for q in range(2, isqrt(p) + 1))
    value = SCALE * target(a)
    LOW = value.numerator // value.denominator
    HIGH = LOW + 1
    rows = small_rows(cutoff)
    prefixes = 0

    def search(i, chosen, counts, slots, low, high, paid5, paid13):
        nonlocal prefixes
        free = slots - len(counts.keys() - chosen.keys())
        if free < 0 or low > HIGH:
            return
        if not slots:
            assert high < LOW, chosen
            return
        if i == len(rows):
            bound = high
            for _ in range(slots):
                bound = upper(bound, cutoff)
            if bound >= LOW:
                assert paid5 == 1
                prefixes += 1
                extend(chosen, counts, slots, low, high, cutoff, paid13, LOW)
            return

        # Give each remaining base its cheapest eligible power.
        # At most 'free' bases can lie outside the current obligations.
        bound = high
        remaining = slots
        seen = set()
        for j in range(i, len(rows)):
            x, p, _, inc = rows[j]
            if p in seen or p in chosen or p ** counts[p] > x:
                continue
            if inc[5] + paid5 > 1 or inc[13] + paid13 > 1:
                continue
            if p not in counts:
                if not free:
                    continue
                free -= 1
            seen.add(p)
            bound = upper(bound, x)
            remaining -= 1
            if not remaining:
                break
        for _ in range(remaining):
            bound = upper(bound, cutoff)
        if bound < LOW:
            return

        x, p, cost, inc = rows[i]
        if (
            p not in chosen
            and p ** counts[p] <= x
            and cost <= slots
            and inc[5] + paid5 <= 1
            and inc[13] + paid13 <= 1
        ):
            new = counts + inc
            new.pop(5, None)
            new.pop(13, None)
            if all(q ** new[q] <= chosen[q] for q in chosen):
                search(
                    i + 1,
                    chosen | {p: x},
                    new,
                    slots - cost,
                    low + low // x,
                    upper(high, x),
                    paid5 + inc[5],
                    paid13 + inc[13],
                )
        search(i + 1, chosen, counts, slots, low, high, paid5, paid13)

    search(0, {}, Counter(roots), a - 6, SCALE, SCALE, 0, 0)
    print(f"a={a} excluded. {len(rows)} small rows, {prefixes} prefixes checked.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check(20, [17, 61681], 10**7)
    check(24, [97, 257, 673], 10**6)
