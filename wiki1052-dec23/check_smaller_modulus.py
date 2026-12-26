"""Reverse placements for a forced prime and the smaller Fermat modulus."""

from array import array
from bisect import bisect_right
from collections import Counter
from math import isqrt
from check_fermat_relation import mers, factors, prime_powers
from sympy import isprime, perfect_power
from functools import lru_cache


@lru_cache(None)
def options(q):
    # All placements at an unseen ordinary bounded top q^f.
    assert q not in mers
    exps = {1 << i for i in range(15)}
    f = 1
    while q**f < 2**52:
        exps.add(f)
        f += 1
    ret = []
    for f in sorted(exps):
        # For f=2^j the first j+1 reverse steps are units,
        # since q^f is 1 modulo 2^(j+2). A simple proper
        # divisor at one of these positions blocks all earlier
        # placements, provided even that position exceeds 2^53.
        if f >= 64 and not (f & (f - 1)):
            depth = f.bit_length()
            assert f * (q.bit_length() - 1) - depth > 53

            def blocked(r):
                z = pow(q, f, r * r)
                for i in range(1, depth + 1):
                    t = z - 1 + (1 << i)
                    if t % r == 0 and t % (r * r) != 0:
                        return True
                return False

            if any(
                blocked(r)
                for r in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
            ):
                continue
        y = q**f
        if y % 3 != 1 and y not in (5, 11):
            continue
        seq = []
        while y > 1:
            if y.bit_length() <= 53:
                seq.append(y)
            if f & (f - 1):
                break
            y += 1
            y //= y & -y
            if y == 1 or (y % 3 != 1 and y not in (3, 5, 11)):
                break
            if any(
                y % r == 0 and y % (r * r) != 0 and y > r
                for r in (
                    3,
                    5,
                    7,
                    11,
                    13,
                    17,
                    19,
                    23,
                    29,
                    31,
                    37,
                    41,
                    43,
                    47,
                    53,
                    59,
                    61,
                    67,
                    71,
                    73,
                    79,
                    83,
                    89,
                    97,
                )
            ):
                break
            if y < 2**64 and not isprime(y) and not perfect_power(y):
                break
        ret.append((f, seq))
    return ret


@lru_cache(maxsize=2000000)
def possible(y):
    return isprime(y) or perfect_power(y)


def run(w, branch):
    assert w in (8, 16) and branch in (0, 5, 1)
    cap = 28100000
    M = 2**w - 1
    residues = {1} | {2**j for j in range(2, w, 4)}
    assert [
        (j, u)
        for j in range(2, w, 4)
        for u in range(w)
        if (5 * 2**u - 1 - 2**j) % M == 0
    ] == [(2, 0), (w - 2, w - 2)]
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

    def search(rows, seen, tips, forced, num, den, special):
        if num >= 2 * den:
            return
        free = [t for t in tips if t not in forced]
        h = 5 - len(tips)
        rset = mers - seen.keys()
        more = forced.keys() - rset
        if len(more) > 2 or any(q in forced for q in (17, 257, 65537)):
            return
        if branch == 5 and (11 in rows or 5 in forced):
            return
        if branch == 0 and not special and not h:
            return
        B = 2**128
        counts[h] += 1
        if counts[h] % 1000000 == 0:
            print("progress", counts, rows, flush=True)
        assert num * (B + 1) < 2 * den * B, (rows, forced)
        cut = 1 + 4 * (h + len(free)) * den * B // (2 * den * B - num * (B + 1))
        last = rows[-1] if rows else 1
        if cut <= last:
            return
        if h and last >= 2**52:
            return
        key = (h, len(more), special)
        if cut > mx[key]:
            mx[key] = cut
            ex[key] = (rows, tips, forced)
        target = min(cut, 2**52 - 1)
        if branch == 0 and h == 1:
            new = []
            for x in free:
                v = tips[x] * 2
                while v <= last + 1:
                    v *= 2
                while v <= target + 1:
                    if (v - 1) % 3 == 1 or v - 1 in (3, 5, 11):
                        new.append(v - 1)
                    v *= 2
            choices = None
            if (
                special and target >= 100000 or target >= 10000000
            ) and more - seen.keys():
                q = min(more - seen.keys())
                allowed = set()
                for f, seq in options(q):
                    if f < forced[q] or q ** f <= last:
                        continue
                    hit = next((x for x in seq if x <= last), None)
                    if hit in (tips[x] for x in free):
                        break
                    allowed.update(y for y in seq if last < y <= target)
                else:
                    counts["forced"] += 1
                    choices = allowed
            if choices is not None:
                new += list(choices)
            elif not special and target < 2**32:
                for r in residues:
                    start = r + M * max(1, (last - r) // M + 1)
                    new += range(start, target + 1, M)
            elif len(more) == 2:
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
                        if (v - 1) % 3 == 1 and (special or (v - 1) % M in residues):
                            new.append(v - 1)
                        v *= 2
            elif target <= cap:
                new += pool[bisect_right(pool, last) : bisect_right(pool, target)]
            else:
                counts["miss"] += 1
                if cut > mx["miss"]:
                    mx["miss"] = cut
                    ex["miss"] = (rows, forced, special)
                return
        elif branch == 1 and h == 1:
            if len(more) < 2:
                if more - seen.keys():
                    (q,) = more - seen.keys()
                    for f, seq in options(q):
                        if f < forced[q] or q ** f <= last:
                            continue
                        hit = next((x for x in seq if x <= last), None)
                        if hit in (tips[x] for x in free):
                            break
                    else:
                        counts["forced"] += 1
                        q = None
                    if q is not None:
                        counts["touch"] += 1
                        if target > mx["touch"]:
                            mx["touch"] = target
                            ex["touch"] = (rows, forced)
                else:
                    counts["other"] += 1
                    if target > mx["other"]:
                        mx["other"] = target
                        ex["other"] = (rows, forced)
            new = []
            for x in free:
                v = tips[x] * 2
                while v <= last + 1:
                    v *= 2
                while v <= target + 1:
                    if (v - 1) % 3 == 1 or v - 1 in (3, 5, 11):
                        new.append(v - 1)
                    v *= 2
        elif h and len(more) < 2 and target <= cap and (branch or special or h > 1):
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
                else:
                    assert h == 1
                    choices = None
                    # A new head is the only way to realise an unseen
                    # forced ordinary top unless a free tip is reached.
                    if cut > cap and more - seen.keys():
                        (q,) = more - seen.keys()
                        allowed = set()
                        for f, seq in options(q):
                            if f < forced[q]:
                                continue
                            if any(tips[x] in seq for x in free):
                                break
                            allowed.update(y for y in seq if last < y <= target)
                        else:
                            choices = allowed
                            counts["forced"] += 1
                    if choices is not None:
                        new += list(choices)
                    elif branch == 0 and not special and target < 2**32:
                        for r in residues:
                            start = r + M * max(1, (last - r) // M + 1)
                            new += list(range(start, target + 1, M))
                    else:
                        counts["miss"] += 1
                        if cut > mx["miss"]:
                            mx["miss"] = cut
                            ex["miss"] = (rows, forced, special)
                        return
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
            if branch == 5 and r == 5 and (v.bit_length() - 3) % w not in (0, w - 2):
                continue
            if not h and all(tips[q] != r for q in free):
                continue
            g = fast(r)
            tt = tips.copy()
            if len(g) == 1 and seen.get(g[0][0]) == g[0][1]:
                q = g[0][0]
                if q not in free:
                    continue
                if branch == 5 and (r + 1) // ((r + 1) & -(r + 1)) == 5 and y % M != 1:
                    continue
                del tt[q]
                tt[p] = y
                search(
                    rows + (y,), seen | {p: e}, tt, forced, num * v, den * y, special
                )
            elif h and y < 2**52:
                if branch == 0 and not special and h == 1 and y % M not in residues:
                    continue
                ff = forced.copy()
                for q, d in g:
                    ff[q] = ff.get(q, 0) + d
                    if q in seen and (q not in tips or ff[q] > seen[q]):
                        break
                else:
                    if h == 1 and len(ff) < 2:
                        continue
                    tt[p] = y
                    search(
                        rows + (y,),
                        seen | {p: e},
                        tt,
                        ff,
                        num * v,
                        den * y,
                        special or y % M in residues,
                    )

    search((), {}, {}, {}, 1, 1, False)
    print(w, branch, counts, mx, ex.get("miss"), flush=True)
    assert not counts["miss"]
    if branch == 1:
        print(ex.get("touch"), ex.get("other"))


if __name__ == "__main__":
    import sys

    run(*map(int, sys.argv[1:]))
