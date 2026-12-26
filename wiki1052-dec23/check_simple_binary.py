"""Finite algebra checks for SimpleBinary.md. No asymptotic cutoff is tested."""

from fractions import Fraction as Q
from itertools import product
from math import comb, prod

from sympy import factorint, n_order

if not __debug__:
    raise RuntimeError("Enable assertions")


def valuation(n, p):
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s


counts = [0, 0, 0, 0]
# Check the local triangular basis signs and the missing-pair count.
for N, M, G in product(range(1, 9), range(1, 9), range(1, 6)):
    for k in range(1, min(M, N) + 1):
        ids = {(u, v) for u in range(N + 1) for v in range(M + 1) if G * u + v >= k}
        lost = (N + 1) * (M + 1) - len(ids)
        assert lost == sum((j + G - 1) // G for j in range(1, k + 1))
        assert sum(2 * u - N for u, v in ids) == sum(
            N - 2 * u for u in range(N + 1) for v in range(M + 1) if G * u + v < k
        )
        for u, v in ids:
            X, Z, alpha = 16, 17, -1
            r = N - u
            assert all((u + t, v) in ids for t in range(r + 1))
            assert (
                sum(
                    comb(r, t) * (-1) ** (r - t) * (X + 1) ** (u + t)
                    for t in range(r + 1)
                )
                == (X + 1) ** u * X**r
            )
            r = M - v
            assert all((u, v + t) in ids for t in range(r + 1))
            assert (
                sum(
                    comb(r, t) * (-alpha) ** (r - t) * Z ** (v + t)
                    for t in range(r + 1)
                )
                == Z**v * (Z - alpha) ** r
            )
            counts[0] += 1

for a in range(1, 97):
    F = 2**a + 1
    primes = factorint(F)
    extra = 1
    for p, f in primes.items():
        i = int(n_order(2, p)) // 2
        g = valuation(2**i + 1, p)
        assert a % i == 0 and (a // i) % 2 == 1 and f == g + valuation(a // i, p)
        extra *= p ** (f - g)
        counts[1] += 1
        for ell, e in product((3, 5, 7, 11, 13), range(1, 19)):
            if (pow(p, e, ell) + 1) % ell:
                continue
            d = int(n_order(p, ell)) // 2
            assert e % d == 0 and (e // d) % 2 == 1
            assert valuation(p**e + 1, ell) == valuation(p**d + 1, ell) + valuation(
                e, ell
            )
            counts[2] += 1
    assert a % extra == 0
    for ell in (3, 5, 7, 11, 13):
        paid = sorted((valuation(p + 1, ell), p) for p in primes if (p + 1) % ell == 0)
        for j in range(1, len(paid) + 1):
            Z = prod(p for _, p in paid[-j:])
            assert F % Z == 0 and (Z - (-1) ** j) % ell ** paid[-j][0] == 0
            counts[3] += 1

for t in range(501):
    x = Q(t, 1000)
    assert x - x * x + (1 - x * x) / 4 == Q(9, 20) - Q(5, 4) * (x - Q(2, 5)) ** 2
print("Triangular expansions, local orders, lifts, successive products", counts)
print("Two-supplier square completion", 501)
