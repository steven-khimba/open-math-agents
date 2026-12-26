"""Bound the smallest payment to a split prime other than 5 when D=5^j.

Mode 3 uses the four common chains for every exponent, with no lower
bound on e. Mode 1 also uses the additional chains when e = 2 mod 4.
See HiddenSplit.md for the argument.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod, isqrt

from check_five_residual import allocations, possible


def search(j, mode):
    count = mx = starts = 0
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
            # Two suppliers and their split target must still be unseen.
            if h <= 2:
                continue
            H = (h * N) // D
            if H <= last:
                continue
            mx = max(mx, H)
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
                        for t in range(t0, h - 2, 2):
                            z = d << t
                            if z > H:
                                break
                            y = z - 1
                            assert y > last and y * D > B and y % 3 == 1
                            if gcd(P, y) != 1 or not possible(y):
                                continue
                            nr = tuple(x for x in R if x not in sub) + (y,)
                            stack.append((y, nr, h - t, b + k, P * y))
                        d *= 5
                        k += 1
    return starts, count, mx


def controls():
    for q in (683, 2731):
        assert all(q % p for p in range(2, isqrt(q) + 1))
    assert 2**11 + 1 == 3 * 683 and 2**13 + 1 == 3 * 2731 and 2732 == 4 * 683
    assert (2**9 + 1) % 9 == 0 and (2**15 + 1) % 9 == 0
    assert 683 % 3 == 2
    for m in (19, 26):
        v = (5**m).bit_length()
        assert v <= 61
        keep = 1 - F(v, 2 * 10**6 - 1)
        for a, bound in ((9, 199000000), (13, 199807072), (17, 199989680)):
            assert 2 * keep / (1 + F(1, 2**a)) > F(bound, 10**8)


if __name__ == "__main__":
    controls()
    for mode, end in ((1, 26), (3, 19)):
        largest = 0
        total = 0
        print("mode j starts states Hmax payment_bound")
        for j in range(1, end + 1):
            starts, count, mx = search(j, mode)
            bound = max(10**6, mx // 2)
            largest = max(largest, bound)
            total += count
            print(mode, j, starts, count, mx, bound, flush=True)
        print("mode", mode, "total states", total, "uniform bound", largest)
