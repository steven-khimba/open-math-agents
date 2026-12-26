"""Five-row-head ledger. Derived from check_six_profiles.py, with a free prime
and an unseen Mersenne prime. The cutoff is also collected before charging any
head outside the allowed support."""

from check_four_relaxed import prime_powers, factors
from bisect import bisect_right
from array import array
from math import isqrt
from collections import Counter
from sympy import isprime

if not __debug__:
    raise RuntimeError("Enable assertions")
mers = {2**k - 1 for k in (3, 5, 7, 13, 17, 19, 31)}
assert mers == {2**k - 1 for k in range(3, 53) if isprime(2**k - 1)}


def run(mode, cap):
    pool = sorted(p for p in prime_powers(cap) if p % 3 == 1 or p in (3, mode))
    small = array("H", [0]) * (cap + 1)
    for r in range(3, isqrt(cap) + 1, 2):
        if not small[r]:
            for i in range(r * r, cap + 1, 2 * r):
                small[i] = r

    def fast(n):
        if n > cap:
            return factors(n)
        f = []
        while n > 1:
            r = small[n] or n
            e = 0
            while n % r == 0:
                n //= r
                e += 1
            f.append((r, e))
        return f

    mx = Counter()
    examples = {}
    count = Counter()

    def update(n, v):
        if mx[n] < v:
            mx[n] = v
            examples[n] = tuple(rows)

    B = 1 << 128
    rows = []

    def visit(seen, tips, forced, num, den):
        if num >= 2 * den:
            return
        free = [t for t in tips if t not in forced]
        h = 5 - len(tips)
        deficit = 2 * den * B - num * (B + 1)
        assert deficit > 0, (tuple(rows), forced)
        cut = 1 + 4 * (h + len(free)) * den * B // deficit
        count[h] += 1
        last = rows[-1] if rows else 1
        if cut <= last:
            return
        assert len(rows) < 50
        if h:
            update(h, cut)
            if not forced or forced.keys() <= mers:
                update("before", cut)
            rset = mers - seen.keys()
            more = forced.keys() - rset
            if len(more) > 1 or len(forced) > 2:
                return
        if h and not more:
            update("open", cut)
            assert cut <= cap, (cut, rows)
            new = pool[bisect_right(pool, last) : bisect_right(pool, cut)]
        else:
            odds = [tips[t] for t in free]
            if h:
                bases = [1]
                for r in more | rset:
                    if 2 * r > cut + 1:
                        continue
                    for z in bases:
                        if 2 * z * r <= cut + 1:
                            bases.append(z * r)
                odds += bases
            new = set()
            for r in odds:
                v = r * 2
                while v <= last + 1:
                    v *= 2
                while v <= cut + 1:
                    if (v - 1) % 3 == 1 or v - 1 in (3, mode):
                        new.add(v - 1)
                    v *= 2
        for y in new:
            if h == 1 and not forced and y > 1000:
                if not any((y + 1) % q == 0 for q in rset) and not any(
                    (y + 1) // ((y + 1) & -(y + 1)) == tips[z] for z in free
                ):
                    continue
            assert y < 2**64
            f = fast(y)
            if len(f) != 1:
                continue
            p, e = f[0]
            if p in seen or forced.get(p, 0) > e:
                continue
            v = y + 1
            r = v // (v & -v)
            move = None
            if r > 1:
                g = fast(r)
                if len(g) == 1 and seen.get(g[0][0]) == g[0][1]:
                    move = g[0][0]
                    if move not in free:
                        continue
            if move is None:
                if not h:
                    continue
                ff = forced.copy()
                for q, d in g if r > 1 else ():
                    ff[q] = ff.get(q, 0) + d
                    if q in seen and (q not in tips or ff[q] > seen[q]):
                        break
                else:
                    if (
                        len(ff) <= 2
                        and (h > 1 or len(ff) == 2)
                        and len(ff.keys() - (rset - {p})) <= 1
                    ):
                        rows.append(y)
                        visit(seen | {p: e}, tips | {p: y}, ff, num * v, den * y)
                        rows.pop()
                continue
            n = tips.copy()
            del n[move]
            n[p] = y
            if p in mers and len(forced.keys() - ((mers - seen.keys() - {p}))) > 1:
                continue
            rows.append(y)
            visit(seen | {p: e}, n, forced, num * v, den * y)
            rows.pop()

    visit({}, {}, {}, 1, 1)
    assert max(mx.values()) < 24000000000000
    print(mode, sum(count.values()), count, mx, examples[1], flush=True)


for mode in (5, 11):
    run(mode, 113000000)
