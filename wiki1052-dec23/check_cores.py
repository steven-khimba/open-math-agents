"""Necessary restrictions for the two cores in apocsupply's desk note 2994894.
Uses trial division and direct modular iteration. Does not check range coverage.
"""
from collections import Counter
from math import prod


def factor(n):
    assert n > 0
    factors = Counter()
    d = 2
    while d*d <= n:
        while n % d == 0:
            n //= d
            factors[d] += 1
        d += 1
    if n > 1:
        factors[n] += 1
    return factors


def half_order(q):
    # First exponent hitting -1, or none if the orbit closes before that.
    x = 1
    for j in range(1, q):
        x = x*2 % q
        if x == q-1:
            return j
        if x == 1:
            return None
    raise AssertionError(q)


def check(core, e, h, missing):
    forced = dict(factor(core))
    assert forced == {3: e, 181: 2}
    source = list(forced)
    paid = Counter()
    while source:
        p = source.pop()
        factors = factor(p**forced[p]+1)
        paid.update(factors)
        for q in factors:
            if q != 2 and q not in forced:
                forced[q] = 1
                source.append(q)
    assert paid[2] == h
    assert {q: v-paid[q] for q, v in forced.items() if v != paid[q]} == {3: missing, 181: 2}
    D = 3**missing * 181**2
    assert prod(p**v+1 for p, v in forced.items()) * D == 2**h * prod(p**v for p, v in forced.items())
    bans = {q: half_order(q) for q in sorted(forced) if q not in (3, 181)}
    bans = {q: j for q, j in bans.items() if j is not None}
    assert half_order(181) == 90
    print(f'core = {core}, e = {e}, h = {h}, D = {D}')
    print('forced simple primes:', sorted(set(forced)-{3, 181}))
    print('forbidden odd multiples, by prime:', bans)


if __name__ == '__main__':
    check(5803512867, 11, 28, 8)
    check(52231615803, 13, 30, 9)
