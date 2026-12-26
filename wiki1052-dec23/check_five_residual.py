"""Finite exclusion of small binary transfers when only 5 splits and a is odd.

Requires the forced powers of FiveChains.md and exponent tests in LiftAscent.md.
The search deliberately accepts some composites. It uses no primality oracle.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd, prod, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def val(y, p):
    k = 0
    while y % p == 0:
        y //= p
        k += 1
    return k


def clusters(mode):
    fixed = [(7, 13), (19, 37, 73), (31, 61), (79,)]
    if mode == 1:
        fixed = [
            (7, 13),
            (19, 37, 73),
            (31, 61, 121, 241),
            (79, 157, 313),
            (127,),
            (199, 397),
            (499, 997),
            (1279,),
        ]
    if mode == 2:
        fixed[-1] = (79, 157, 313)
    for chain in fixed:
        for i, x in enumerate(chain):
            rem = x + 1
            for p in (2, 5):
                rem //= p ** val(rem, p)
            assert rem == (chain[i - 1] if i else 1)
    return fixed


@lru_cache(maxsize=300000)
def possible(y):
    # Every candidate is odd and 1 mod 3. Admit all base-two Fermat
    # pseudoprimes, all squares and all odd powers with base at least 7.
    if y % 5 == 0:
        return False
    if pow(2, y - 1, y) == 1 or isqrt(y) ** 2 == y:
        return True
    k = 3
    while 7**k <= y:
        lo, hi = 7, 1 << ((y.bit_length() + k - 1) // k)
        while lo <= hi:
            mid = (lo + hi) // 2
            z = mid**k
            if z == y:
                return True
            if z < y:
                lo = mid + 1
            else:
                hi = mid - 1
        k += 2
    return False


def allocations(j, mode):
    v = (5**j).bit_length()
    fixed = clusters(mode)
    req = {x for seq in fixed for x in seq}
    mandatory = set(fixed[0] if mode == 1 else fixed[-1] if mode == 2 else ())
    stop = (1, 13, 313, 1)[mode]
    locked = {x for seq in fixed for x in seq[:-1]}
    total = F(2**v, 5**j)
    for mask in range(1 << len(fixed)):
        take = {x for i, seq in enumerate(fixed) if mask >> i & 1 for x in seq}
        if not mandatory.issubset(take):
            continue
        if sum(val(x + 1, 5) for x in req - take) > j:
            continue
        h = v - sum(val(x + 1, 2) for x in take)
        if h < 1:
            continue
        A = prod(F(x + 1, x) for x in take)
        if A >= total:
            continue
        if prod(F(x + 1, x) for x in req - take) * F(4, 3) >= 2 / total:
            continue
        R = tuple(sorted(take - locked - {stop}))
        b = j + sum(val(x + 1, 5) for x in take)
        assert total / A == F((prod(R) * stop) << h, 5**b)
        yield stop, R, h, b, prod(take)


def search(j, mode, check_last=True):
    count = mx = starts = 0
    emin = (0, 102, 104, 1024)[mode]
    for stop, roots, rem, w, S in allocations(j, mode):
        starts += 1
        stack = [(5, roots, rem, w, S)]
        while stack:
            last, R, h, b, P = stack.pop()
            count += 1
            # Remaining abundance is N/B. The direct root at stop is
            # reserved for 5 and never an input to an ordinary row.
            N = (prod(R) * stop) << h
            B = 5**b
            D = N - B
            assert D > 0
            if h == 1:
                if (
                    D == 1
                    and b >= emin
                    and (val(b, 2) == mode if mode < 3 else b % 8 == 0)
                ):
                    raise AssertionError(("possible completion", j, mode, P, R, h, b))
                continue
            H = (h * N) // D
            if H <= last:
                continue
            mx = max(mx, H)
            maxk = (H + 1).bit_length() // 2
            if ((b + maxk + h.bit_length()) << (h - 2)) < emin:
                continue
            # y+1 must lie in (N/D,H], and y must exceed last.
            lower = max(last + 1, N // D)
            for l in range(len(R) + 1):
                for sub in combinations(R, l):
                    d = prod(sub)
                    k = 0
                    while d * 2 <= H:
                        # t+k odd. Start at the first positive t with 2^t*d>lower.
                        t0 = max(1, (lower // d).bit_length())
                        t0 += (t0 + k + 1) % 2
                        for t in range(t0, h, 2):
                            z = d << t
                            if z > H:
                                break
                            y = z - 1
                            assert y > last and y * D > B and y % 3 == 1
                            if ((b + k + h.bit_length()) << (h - t - 1)) < emin:
                                continue
                            if (
                                check_last
                                and t == h - 1
                                and 5**k * D - (5**k * N) // z != 1
                            ):
                                continue
                            if gcd(P, y) != 1 or not possible(y):
                                continue
                            nr = tuple(x for x in R if x not in sub) + (y,)
                            stack.append((y, nr, h - t, b + k, P * y))
                        d *= 5
                        k += 1
    print(mode, j, starts, count, mx, flush=True)
    return count


def controls():
    for q in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        for e in range(1, 21):
            y = q**e
            if y % 3 == 1:
                assert possible(y)
    # The v2(e)=2 branch cannot gain another factor of 313.
    assert 5**4 + 1 == 2 * 313
    assert all(5009 % p for p in range(2, isqrt(5009) + 1))
    assert (
        5009 % 3 == 2
        and pow(5, 4 * 313, 5009) == 5008
        and pow(5, 4 * 313, 5009**2) != 5009**2 - 1
    )
    # Synthetic check of the update even when the remaining row count is small.
    for j in range(1, 100):
        for h in range(2, 12):
            for d in (1, 7, 13, 7 * 13):
                for k in range(4):
                    for t in range(1, h):
                        z = d * 5**k << t
                        N = 7 * 13 << h
                        B = 5**j
                        assert (
                            7 * 13 // d * (z - 1) << (h - t)
                        ) - B * 5**k == 5**k * (N - B) - (5**k * N) // z


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser()
    parser.add_argument(
        "--full-last",
        action="store_true",
        help="Enumerate the final rows without the deficit shortcut",
    )
    args = parser.parse_args()
    controls()
    print("class j allocations states maximum_cutoff")
    for mode, limit in ((1, 26), (2, 20), (3, 19)):
        total = sum(search(j, mode, not args.full_last) for j in range(1, limit + 1))
        print(
            "class", mode, "excluded through", limit, "total states", total, flush=True
        )
