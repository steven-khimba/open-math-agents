"""Reverse placements for a forced prime and the smaller Fermat modulus."""

from array import array
from bisect import bisect_right
from collections import Counter
from math import isqrt
from check_fermat_relation import mers, factors, prime_powers


from check_smaller_placement import options, possible


def run():
    cap = 28100000
    pool = sorted(p for p in prime_powers(cap) if p % 3 == 1 or p in (3, 5, 11))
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
    ex = {}
    counts = Counter()

    def search(rows, seen, tips, forced, num, den):
        if num >= 2 * den:
            return
        free = [t for t in tips if t not in forced]
        h = 5 - len(tips)
        rset = mers - seen.keys()
        more = forced.keys() - rset
        if len(more) > 2 or any(q in forced for q in (17, 257, 65537)):
            return
        assert h >= 1
        B = 2**128
        counts[h] += 1
        if counts[h] % 200000 == 0:
            print("progress", counts, rows, flush=True)
        assert num * (B + 1) < 2 * den * B, (rows, forced)
        cut = 1 + 4 * (h + len(free)) * den * B // (2 * den * B - num * (B + 1))
        last = rows[-1] if rows else 1
        if cut <= last:
            return
        if h and last >= 2**52:
            return
        key = (h, len(more))
        if cut > mx[key]:
            mx[key] = cut
            ex[key] = (rows, tips, forced)
        target = min(cut, 2**52 - 1)
        if h == 1:
            choices = None
            for q in sorted(more - seen.keys()):
                allowed = set()
                for f, seq in options(q):
                    if f < forced[q] or (f <= 52 and q**f <= last):
                        continue
                    hit = next((x for x in seq if x <= last), None)
                    if hit in (tips[x] for x in free):
                        break
                    allowed.update(y for y in seq if last < y <= target)
                else:
                    choices = allowed if choices is None else choices & allowed
                    if not choices:
                        break
            if choices is None and len(more) == 2:
                bases = [1]
                for r in more | rset:
                    if 2 * r > target + 1:
                        continue
                    for z in bases:
                        if 2 * z * r <= target + 1:
                            bases.append(z * r)
                choices = set()
                for z in bases:
                    v = 2 * z
                    while v <= last + 1:
                        v *= 2
                    while v <= target + 1:
                        if (v - 1) % 3 == 1:
                            choices.add(v - 1)
                        v *= 2
            minimum = max(last, num // (2 * den - num))
            if choices is not None:
                choices = [x for x in sorted(choices) if x > minimum]
            kind = "free" if choices is None else "fixed"
            if (choices is None or choices) and target > minimum:
                if choices is None:
                    assert target <= 112629913
                counts[kind] += 1
                counts[kind + " candidates"] += (
                    target - minimum if choices is None else len(choices)
                )
                print(
                    num,
                    den,
                    minimum,
                    target,
                    len(free),
                    *(tips[x] for x in free),
                    -1 if choices is None else len(choices),
                    *(choices or []),
                    file=out
                )
            new = []
            for x in free:
                v = tips[x] * 2
                while v <= last + 1:
                    v *= 2
                while v <= target + 1:
                    if (v - 1) % 3 == 1 or v - 1 in (3, 5, 11):
                        new.append(v - 1)
                    v *= 2
        elif len(more) < 2:
            assert target <= cap
            new = pool[bisect_right(pool, last) : bisect_right(pool, target)]
        else:
            new = []
            for x in free:
                v = tips[x] * 2
                while v <= last + 1:
                    v *= 2
                while v <= cut + 1:
                    if (v - 1) % 3 == 1 or v - 1 in (3, 5, 11):
                        new.append(v - 1)
                    v *= 2
            if h:
                if len(more) == 2:
                    bases = [1]
                    for r in more | rset:
                        if 2 * r > target + 1:
                            continue
                        for z in bases:
                            if 2 * z * r <= target + 1:
                                bases.append(z * r)
                    for z in bases:
                        v = 2 * z
                        while v <= last + 1:
                            v *= 2
                        while v <= target + 1:
                            if v - 1 < 2**52 and (v - 1) % 3 == 1:
                                new.append(v - 1)
                            v *= 2
        for y in new:
            if y % 2 == 0 or (y % 3 != 1 and y not in (3, 5, 11)):
                continue
            if y % 3 == 2 and any(x % 3 == 2 for x in rows):
                continue
            assert y < 2**64, (rows, y)
            if y > cap and not possible(y):
                continue
            fy = fast(y)
            if len(fy) != 1:
                continue
            p, e = fy[0]
            if p in seen or forced.get(p, 0) > e:
                continue
            v = y + 1
            r = v // (v & -v)
            g = fast(r)
            tt = tips.copy()
            if len(g) == 1 and seen.get(g[0][0]) == g[0][1]:
                q = g[0][0]
                if q not in free:
                    continue
                del tt[q]
                tt[p] = y
                search(rows + (y,), seen | {p: e}, tt, forced, num * v, den * y)
            elif h and y < 2**52:
                assert h > 1
                ff = forced.copy()
                for q, d in g:
                    ff[q] = ff.get(q, 0) + d
                    if q in seen and (q not in tips or ff[q] > seen[q]):
                        break
                else:
                    tt[p] = y
                    search(
                        rows + (y,),
                        seen | {p: e},
                        tt,
                        ff,
                        num * v,
                        den * y,
                    )

    search((), {}, {}, {}, 1, 1)
    print(counts, mx, flush=True)
    assert counts["fixed"] + counts["free"] == 9806


if __name__ == "__main__":
    import sys

    with open(sys.argv[1], "w") as out:
        run()
