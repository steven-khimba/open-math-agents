"""Five ordinary paths, with a special head or a prescribed move from 5.

Run with Python 3 and SymPy, keeping assertions enabled.
"""

from array import array
from bisect import bisect_right
from collections import Counter
from math import isqrt

from check_four_relaxed import factors, prime_powers

if not __debug__:
    raise RuntimeError("Enable assertions")
mers = {2**j - 1 for j in (3, 5, 7, 13, 17, 19, 31)}
M = 2**32 - 1
assert 3 * 5 * 17 * 257 * 65537 == M
assert [
    (j, u) for j in range(2, 32, 4) for u in range(32) if (5 * 2**u - 1 - 2**j) % M == 0
] == [(2, 0), (30, 30)]
assert all(pow((1 + 2**j) % 17, 8, 17) == 16 for j in range(2, 32, 4))


def large_head():
    k, depth, cap = 4, 50, 28100000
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
        # Reserve one of the five head slots for the congruence class.
        # h=0 allows its insertion, h=-1 allows only pure extensions.
        h = k - len(tips)
        deficit = 2 * den * B - num * (B + 1)
        assert deficit > 0, (rows, num, den)
        cut = 1 + (4 * (h + len(free) + 1) * den * B) // deficit
        stops["largest cutoff"] = max(stops["largest cutoff"], cut)
        if cut <= last:
            return
        more = forced.keys() - (mers - seen.keys())
        if len(more) > 2 or any(q in forced for q in (17, 257, 65537)):
            return
        if h > 0:
            assert cut < 2**32
        if h == 0 and cut >= 2**32:
            stops["high"] += 1
            for j in (0, 2, 6, 10, 14, 18, 22, 26, 30):
                for x in range(M + 2**j, cut + 1, M):
                    if x % 2 == 0 or x <= last:
                        continue
                    if len(factors(x)) != 1:
                        continue
                    p, e = factors(x)[0]
                    if p in seen or forced.get(p, 0) > e:
                        continue
                    z = factors(x + 1)
                    if len(z) == 1 and seen.get(z[0][0]) == z[0][1]:
                        continue
                    ff = forced.copy()
                    for q, d in z:
                        ff[q] = ff.get(q, 0) + d
                        if q in seen and (q not in tips or ff[q] > seen[q]):
                            break
                    else:
                        if len(ff.keys() - (mers - seen.keys())) > 2:
                            continue
                        stops["insertions"] += 1
                        search(
                            rows + (x,),
                            seen | {p: e},
                            tips | {p: x},
                            ff,
                            num * (x + 1),
                            den * x,
                        )
        if len(rows) >= depth or (cut > cap and h > 0):
            misses.append((rows, cut, h, forced))
            return
        if h > 0:
            new = pool[bisect_right(pool, last) : bisect_right(pool, cut)]
        else:
            new = []
            for t in free:
                x = 2 * tips[t]
                while x <= last + 1:
                    x *= 2
                while x <= cut + 1:
                    new.append(x - 1)
                    x *= 2
        for y in new:
            assert y < 2**64, (y, rows)
            f = fast(y)
            if len(f) != 1:
                continue
            p, e = f[0]
            if p in seen or forced.get(p, 0) > e:
                continue
            if (p == 3 and e != 1) or (
                y % 3 == 2 and (y not in (5, 11) or any(t % 3 == 2 for t in rows))
            ):
                continue
            move = None
            v = y + 1
            r = v // (v & -v)
            if r > 1:
                if h <= 0 and all(tips[t] != r for t in free):
                    continue
                g = fast(r)
                if len(g) == 1 and seen.get(g[0][0]) == g[0][1]:
                    move = g[0][0]
                    if move not in free:
                        continue
            newforce = forced
            if move is None:
                if h <= 0:
                    continue
                newforce = forced.copy()
                for q, d in g if r > 1 else ():
                    newforce[q] = newforce.get(q, 0) + d
                    if q in seen and (q not in tips or newforce[q] > seen[q]):
                        break
                else:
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

    search((), {}, {}, {}, 1, 1)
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


def from_five():
    mode, cap = 5, 8100000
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
        if 5 in forced or any(q in forced for q in (17, 257, 65537)):
            return
        rset = mers - seen.keys()
        more = forced.keys() - rset
        if len(more) > 2:
            return
        if h:
            update(h, cut)
            if not forced or forced.keys() <= mers:
                update("before", cut)
        # Until both arbitrary bases are used try every allowed row.
        # Afterwards an extra head must pay an existing or unseen Mersenne base.
        if h and len(more) < 2:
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
            assert y < 2**64, (y, rows, forced)
            f = fast(y)
            if len(f) != 1:
                continue
            p, e = f[0]
            if p in seen or forced.get(p, 0) > e:
                continue
            v = y + 1
            r = v // (v & -v)
            # v=5*2**u when r=5, so u=v.bit_length()-3.
            if r == 5 and (v.bit_length() - 3) % 32 not in (0, 30):
                continue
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
                        len(ff) <= 9
                        and (h > 1 or len(ff) >= 2)
                        and len(ff.keys() - (rset - {p})) <= 2
                    ):
                        rows.append(y)
                        visit(seen | {p: e}, tips | {p: y}, ff, num * v, den * y)
                        rows.pop()
                continue
            n = tips.copy()
            del n[move]
            n[p] = y
            if p in mers and len(forced.keys() - (mers - seen.keys() - {p})) > 2:
                continue
            rows.append(y)
            visit(seen | {p: e}, n, forced, num * v, den * y)
            rows.pop()

    visit({}, {}, {}, 1, 1)

    print(mode, sum(count.values()), count, mx, examples[1], flush=True)


if __name__ == "__main__":
    from_five()
    large_head()
