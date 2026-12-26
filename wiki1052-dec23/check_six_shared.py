"""Five bounded heads with 5 and a free recipient, adapted from check_five_relaxed."""

from array import array
from bisect import bisect_right
from collections import Counter
from math import isqrt

from check_five_relaxed import factors, prime_powers
from check_six_smooth import run as fixed_ledger


def run(k, depth, cap, exp):
    assert k == 5
    A = 128
    B = 2**A
    pool = sorted(prime_powers(cap))
    small = array("H", [0]) * (cap + 1)
    for r in range(3, isqrt(cap) + 1, 2):
        if not small[r]:
            for v in range(r * r, cap + 1, 2 * r):
                small[v] = r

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

    counts = Counter()
    misses = []
    best = (0, ())
    stops = Counter()

    def search(rows, seen, tips, forced, num, den):
        nonlocal best
        if num >= 2 * den:
            return
        last = rows[-1] if rows else 1
        counts[len(rows)] += 1
        if last > best[0]:
            best = last, rows
        free = [t for t in tips if t not in forced]
        h = k - len(tips)
        deficit = 2 * den * B - num * (B + 1)
        assert deficit > 0, (rows, num, den)
        cut = 1 + (4 * (h + len(free)) * den * B) // deficit
        stops["largest cutoff"] = max(stops["largest cutoff"], cut)
        if cut <= last:
            return
        if len(rows) >= depth:
            misses.append((rows, cut, h, forced))
            return
        new = []
        if h and len(forced) == 1:
            stops["without"] = max(stops["without"], cut)
        odds = [tips[t] for t in free]
        if h and len(forced) == 1:
            assert cut <= cap, (cut, rows)
            new = pool[bisect_right(pool, last) : bisect_right(pool, cut)]
            odds = []
        if h and len(forced) == 2:
            z = 1
            while 2 * z <= cut + 1:
                zz = z
                while 2 * zz <= cut + 1:
                    odds.append(zz)
                    zz *= 5
                z *= next(q for q in forced if q != 5)
        for r in odds:
            x = 2 * r
            while x <= last + 1:
                x *= 2
            while x <= cut + 1:
                new.append(x - 1)
                x *= 2
        for y in new:
            if y > 5**exp and 5 not in seen:
                continue
            if exp == 4 and any(y > x and x not in seen for x in (79, 157, 313)):
                continue
            if len(rows) < 4 and y != (3, 7, 11, 13)[len(rows)]:
                continue
            if y % 3 != 1 and y not in (3, 11):
                continue
            assert y < 2**64, (y, rows, forced)
            f = fast(y)
            if len(f) != 1:
                continue
            p, e = f[0]
            if p == 5 and e != exp:
                continue
            if p in seen or forced.get(p, 0) > e:
                continue
            move = None
            v = y + 1
            r = v // (v & -v)
            if r > 1:
                if not h and all(tips[t] != r for t in free):
                    continue
                g = fast(r)
                if len(g) == 1 and seen.get(g[0][0]) == g[0][1]:
                    move = g[0][0]
                    if move not in free:
                        continue
            newforce = forced
            if move is None:
                if not h:
                    continue
                newforce = forced.copy()
                for q, d in g if r > 1 else ():
                    newforce[q] = newforce.get(q, 0) + d
                    if q == 5 and newforce[q] > exp:
                        break
                    if q in seen and (q not in tips or newforce[q] > seen[q]):
                        break
                else:
                    if len(newforce) <= 2:
                        search(
                            rows + (y,),
                            seen | {p: e},
                            tips | {p: y},
                            newforce,
                            num * (y + 1),
                            den * y,
                        )
                continue
            n = tips.copy()
            del n[move]
            n[p] = y
            search(rows + (y,), seen | {p: e}, n, newforce, num * (y + 1), den * y)

    search((), {}, {}, {5: 1}, 1, 1)
    print("prefixes", sum(counts.values()))
    print(
        k,
        counts,
        stops,
        "largest",
        best,
        "misses",
        len(misses),
        sorted(misses, key=lambda m: -m[1])[:3],
    )
    assert not misses


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 5**22 < 2**52 < 5**24
    possible = []
    for e in range(2, 24, 2):
        f = factors((5**e + 1) // 2)
        print("e", e, "W factors", f)
        if len(f) == 1:
            possible.append(e)
    assert possible == [2, 4]
    for x, y in zip((625, 313, 157), (313, 157, 79)):
        assert x + 1 == 2 * y and factors(y) == ((y, 1),)
        print("support", (5, y), "prefixes and cutoff", fixed_ledger((5, y)))
    for e in possible:
        print("mandatory power", 5**e)
        run(5, 50, 5_000_000, e)
