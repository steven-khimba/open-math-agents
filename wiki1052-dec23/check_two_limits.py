"""Odd-gap cycles for small-prime denominators of rational reverse limits."""

from itertools import product
from math import gcd, lcm, prod

from sympy import n_order, primitive_root

if not __debug__:
    raise RuntimeError("Enable assertions")


def representatives(factors):
    """Represent units modulo m / <2>, adding coprime components by CRT."""
    m = d = 1
    xs = [0]
    for q in factors:
        v = int(n_order(pow(2, d, q), q))
        g = int(primitive_root(q))
        phi = sum(gcd(i, q) == 1 for i in range(q))
        assert int(n_order(g, q)) == phi and phi % v == 0
        rs = [pow(g, i, q) for i in range(phi // v)]
        u = pow(m, -1, q)
        xs = [x + (y - x) * u % q * m for x in xs for y in rs]
        d *= v
        m *= q
    return m, d, xs


def check():
    for q in (1093, 3511):
        assert pow(2, q - 1, q**2) == 1 and pow(2, q - 1, q**3) != 1
    components = ((1, 3, 9, 27), (1, 5), (1, 7), (1, 13), (1, 1093), (1, 3511))
    count = orbits = worst = 0
    for primes in product(*components):
        factors = [q for q in primes if q != 1]
        if not factors:
            continue
        period = lcm(*(int(n_order(2, q)) for q in factors))
        if any(pow(2, period, q * (3 if q in (9, 27) else q)) != 1 for q in factors):
            continue
        m, d, xs = representatives(factors)
        assert d == period and m == prod(factors)
        count += 1
        orbits += len(xs)
        longest = 0
        for x in xs:
            y = x // (x & -x)
            start = y
            for i in range(1, d + 1):
                z = y + m
                gap = (z & -z).bit_length() - 1
                if gap % 2 == 0:
                    longest = max(longest, i)
                    break
                y = z >> gap
                assert y != start, (m, start)
            else:
                raise AssertionError((m, start))
        print(m, d, len(xs), longest)
        worst = max(worst, longest)
    print("denominators", count, "orbits", orbits, "latest even step", worst)


if __name__ == "__main__":
    check()
