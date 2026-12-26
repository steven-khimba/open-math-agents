"""Small binary exponents with exactly five simple odd primes."""

from check_four_simple import factor, primes, target, character_vectors, possible_spans
from math import isqrt, prod
from check_twenty import output, small_rows, extend
from collections import Counter


def factorint(n):
    c = Counter()
    for q in range(3, isqrt(n) + 1, 2):
        while n % q == 0:
            n //= q
            c[q] += 1
    if n > 1:
        c[n] += 1
    return c


def init(a, q):
    c = Counter()
    t = 0
    for n in (2**a + 1, q + 1):
        d, odd = output(n - 1)
        t += d
        c.update(factorint(odd))
    if c[5] > 1 or c[13] > 1 or c[q] > 1:
        return None
    goals = {5, 13, q}
    need = {v for v in goals if not c[v]}
    for v in goals:
        c.pop(v, None)
    return c, a - 6 - t, need


def run(a, q, cut, known_rows, relaxed=False):
    if relaxed:
        roots = {16: [65537], 20: [17,61681], 24: [97,257,673]}
        x = Counter(roots[a]), a-7, {5,13}
    else:
        x = init(a, q)
    if x is None:
        return 0
    c, m, need = x
    if len(c) > m:
        return 0
    T = target(a) / factor(q, 1)
    base = 10**36
    L = T.numerator * base // T.denominator
    high_target = target(a) * base if relaxed else L+1
    rows = []
    for z, p, d, inc in known_rows:
        if p == q:
            continue
        got = {v for v in (5, 13, q) if inc[v]}
        if got <= need and all(inc[v] == 1 for v in got):
            rows.append(
                (z, p, d, Counter({r: v for r, v in inc.items() if r not in got}), got)
            )
    rows.sort()

    def rec(i, chosen, c, m, need, lo, hi):
        if lo > high_target or m < len(c.keys() - chosen.keys()):
            return 0
        if m == 0:
            assert hi < L or (need and not relaxed)
            return 0
        if i == len(rows):
            prefix_high = hi
            for p in c.keys() - chosen.keys():
                z = p ** max(2, c[p])
                while z <= cut:
                    z *= p
                hi += hi // z + 1
            for j in range(m - len(c.keys() - chosen.keys())):
                hi += hi // cut + 1
            if hi >= L:
                if a == 24:
                    assert 5 not in need
                    extend(chosen,c,m,lo,prefix_high,cut,int(13 not in need),L,
                           upper_goal=high_target,ceiling=q)
                else:
                    survivors.append((q, chosen, m, need, c.keys() - chosen.keys()))
            return int(hi >= L)
        free = m - len(c.keys() - chosen.keys())
        bound = hi
        remaining = m
        seen = set()
        for z, p, d, inc, got in rows[i:]:
            if p in seen or p in chosen or p ** c[p] > z or not got <= need:
                continue
            if p not in c:
                if free == 0:
                    continue
                free -= 1
            seen.add(p)
            bound += bound // z + 1
            remaining -= 1
            if not remaining:
                break
        for _ in range(remaining):
            bound += bound // cut + 1
        if bound < L:
            return 0
        z, p, d, inc, got = rows[i]
        total = 0
        if p not in chosen and p ** c[p] <= z and got <= need and d <= m:
            new = c + inc
            if all(r ** new[r] <= chosen[r] for r in chosen):
                total += rec(
                    i + 1,
                    chosen | {p: z},
                    new,
                    m - d,
                    need - got,
                    lo + lo // z,
                    hi + hi // z + 1,
                )
        return total + rec(i + 1, chosen, c, m, need, lo, hi)

    return rec(0, {}, c, m, need, base, base)


def bound_q(a):
    limit = target(a) / factor(2000, 1)
    roots = set(factorint(2**a + 1)) - {5, 13}
    assert max(roots) < 2000
    blocked = {3, 7} | (factorint(2**a + 1).keys() & {5, 13})
    rows = []
    for p in primes(500):
        if p in roots:
            continue
        k = next(e for e in (2, 3, 4) if all((p**e + 1) % q for q in blocked))
        rows.append((p**k, p))
    rows.sort()
    assert rows[10][0] < 500**2
    best = prod(factor(r) for r in roots)
    chosen = rows[: a - 7 - len(roots)]
    best *= prod(factor(x, 1) for x, p in chosen)
    if a != 12:
        assert best < limit
        return
    assert chosen == [(121, 11), (361, 19), (529, 23)]
    # For 11 the next best factor is 29 squared. For 17
    # the root is compulsory, so its replacement costs a cube.
    assert best * factor(29) / factor(11) < limit
    assert best * factor(17, 3) / factor(17) < limit
    assert 11**2 + 1 == 2 * 61 and 17**2 + 1 == 2 * 5 * 29
    assert prod(factor(r) for r in (11, 17, 29, 61, 241)) < limit


def bound_twenty(rows):
    assert 2**20+1 == 17*61681
    assert all(61681 % d for d in range(2, isqrt(61681)+1))
    assert run(20, 10**9, 10**7, rows, relaxed=True) == 1
    assert len(survivors) == 1
    _, chosen, slots, missing, required = survivors.pop()
    assert chosen == {p:p*p for p in (11,17,19,31,331,571)}
    assert slots == 7 and not missing
    assert required == {1889,37,163021,61681,61,181,29}
    # All available slots are committed. The four prospective
    # powers below 10^9 that pass the simple-target test
    # have a new prime factor smaller than q.
    choices = []
    for p in required:
        x = p*p
        while x <= 10**9:
            if x > 10**7 and all((x+1)%r for r in (3,5,7,13)):
                choices.append(x)
                _, odd = output(x)
                assert any(r not in required and r not in chosen
                           for r in factorint(odd))
            x *= p
    assert sorted(choices) == sorted([29**6,37**5,61**4,61**5])
    bound = prod(factor(p) for p in chosen) * factor(10**9,1)**slots
    assert bound < target(20)/factor(10**9,1)
    print("a=20 requires q < 10^9")


def check():
    cut = 10**7
    rows = small_rows(cut)
    bound_twenty(rows)
    assert 2**24+1 == 97*257*673
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (97,257,673))
    assert run(24,10**11,cut,rows,relaxed=True) == 201
    print("a=24 requires q < 10^11")
    for a in (12, 14, 16, 18):
        if a == 16:
            # At q >= 10000 the binary factor 65537 cannot be q
            # because its successor pays 3. Allow both simple targets
            # as optional payments, omit the q obligation entirely.
            assert 2**16 + 1 == 65537 and (65537+1)%3 == 0
            assert all(65537%d for d in range(2,257))
            assert not run(16, 10000, cut, rows, relaxed=True)
        else:
            bound_q(a)
        survivors.clear()
        for q in primes(9999 if a == 16 else 1999):
            if q >= 67 and (q + 1) % 3 and (q + 1) % 7:
                run(a, q, cut, rows)
        if a == 12:
            assert not survivors
        elif a == 16:
            assert len(survivors) == 4
            for q, chosen, slots, need, required in survivors:
                assert q in (67, 73) and slots == len(required) == 5
                assert need == {q, 13} and 65537 in required
                assert (65537**2+1)%5 == 0
                known = required | chosen.keys() | {q, 13}
                for p in known - {65537}:
                    power = 4
                    while 2*power <= p-1:
                        if pow(65537,power,p) == p-1:
                            assert p == 17 and power == 4
                        power *= 2
                assert (65537**4+1) % (17**2) != 0
                assert (65537**4+1)//2 > 17
        elif a == 14:
            assert survivors == [
                (157, {11: 121, 41: 1681, 61: 3721}, 4, {13, 157}, {29, 113, 79, 1861})
            ]
            assert pow(113, 39, 157) == 1
            for p, r in ((29, 421), (79, 3121), (1861, 1229)):
                assert pow(p, 26, 157) == 156 and pow(p, 2, 157) != 156
                assert (p * p + 1) % r == 0
                assert r not in {11, 41, 61, 29, 113, 79, 1861, 5, 13, 157}
                assert all(r % d for d in range(2, isqrt(r) + 1))
        else:
            assert survivors == [
                (
                    73,
                    {29: 841, 41: 1681, 101: 10201, 271: 73441},
                    7,
                    {73},
                    {37, 109, 421, 5101, 36721},
                )
            ]
            occupied = {29, 41, 101, 271, 37, 109, 421, 5101, 36721}
            assert all(not (p + 1) % v for p, v in ((109, 5), (36721, 7)))
            assert all(not (p * p + 1) % 13 for p in (109, 421))
            targets = tuple(sorted(occupied))
            groups = [
                character_vectors(p, targets, occupied, k)
                for p, k in ((109, 4), (36721, 2))
            ]
            assert all(0 not in group for group in groups)
            assert 421 + 1 == 2 * 211 and 211 not in occupied and 211 % 4 == 3
            groups.append(character_vectors(421, targets, occupied, 4))
            assert not possible_spans(groups, 1)
        print(f"a={a} excluded for five simple odd primes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    survivors = []
    check()
