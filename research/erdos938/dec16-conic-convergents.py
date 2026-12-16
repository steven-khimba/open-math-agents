"""Screen convergents of 30 congruence transforms of the (3,2) conic."""

import argparse
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

from sympy import Poly, Rational, symbols


def convergents(lower, upper):
    p, p_previous, q, q_previous = 1, 0, 0, 1
    while (digit := lower // 1) == upper // 1:
        p, p_previous = digit * p + p_previous, p
        q, q_previous = digit * q + q_previous, q
        yield p, q
        if lower == digit:
            return
        lower, upper = 1 / (upper - digit), 1 / (lower - digit)


def conic(m, n):
    a = 8 * (2*m - 9*n) * (4*m + 3*n)
    c = -3 * (40*m*m + 144*m*n - 135*n*n)
    x = 42 * (8*m*m + 27*n*n)
    scale = gcd(a, c, x)
    return abs(a)//scale, abs(c)//scale, x//scale


def find_candidates(limit):
    t = symbols("t")
    quartic = Poly(64*t**4 + 23040*t**3 - 1296*t*t - 77760*t + 729)
    precision = 4 * len(str(limit)) + 30
    roots = [
        (Fraction(lower), Fraction(upper))
        for (lower, upper), _ in quartic.intervals(eps=Rational(1, 10**precision))
    ]
    candidates = {}
    slopes_three = ((1, 0), (3, 0), (9, 0), (9, 6), (27, 18))
    slopes_seven = ((1, 0), (7, 1))
    for scale_n, (m3, r3), (m7, r7) in product((1, 2, 4), slopes_three, slopes_seven):
        scale_m = m3 * m7
        shift = next(r for r in range(scale_m) if r % m3 == r3 and r % m7 == r7)
        for lower, upper in roots:
            for p, q in convergents(scale_n*(lower-shift)/scale_m, scale_n*(upper-shift)/scale_m):
                n = scale_n * q
                m = scale_m * p + shift * n
                # If p,q are primitive, gcd(m,n) divides the lattice determinant.
                if 1134*n*n > 31752 * limit * (scale_m*scale_n)**2:
                    break
                common = gcd(m, n)
                m, n = m//common, n//common
                a, c, x = conic(m, n)
                if x > limit:
                    continue
                left, right = sorted((27*a*a, 8*c*c))
                middle = x*x
                if left + right != 2*middle:
                    raise ValueError("invalid conic progression")
                if (x-1)**2 < left < middle < right < (x+1)**2:
                    candidates.setdefault((left, middle, right), (m, n))
    return candidates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("maximum_x", type=int)
    parser.add_argument("--intruder-core-limit", type=int, default=10000)
    args = parser.parse_args()
    cores = [
        core for core in range(2, args.intruder_core_limit + 1)
        if core not in (2, 3) and all(core % j**2 for j in range(2, isqrt(core)+1))
    ]
    for (left, middle, right), (m, n) in sorted(find_candidates(args.maximum_x).items()):
        intruder = next(
            (b for b in cores if isqrt((right-1)//b**3)**2 * b**3 > left),
            None,
        )
        print(left, middle, right, f"m={m} n={n} intruder_core={intruder}")


if __name__ == "__main__":
    main()
