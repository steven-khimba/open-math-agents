from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, prod

from sympy import factorint, isprime, primerange


@lru_cache(maxsize=None)
def exact_factors(value):
    assert 0 < value < 2**64
    factors = tuple((int(p), int(e)) for p, e in factorint(value).items())
    assert all(isprime(p) for p, _ in factors)
    assert prod(p**e for p, e in factors) == value
    return factors


@lru_cache(maxsize=None)
def pratt_of_prime(p):
    if p == 2:
        return Counter()
    weight = pratt(p + 1)
    weight[p] += 1
    return weight


def pratt(value):
    weight = Counter()
    for p, e in exact_factors(value):
        for r, k in pratt_of_prime(p).items():
            weight[r] += e * k
    return weight


def v2(n):
    return (n & -n).bit_length() - 1


cases = Counter()
finite_core = []
for m in primerange(3, 62):
    t = 2 ** ((m + 1) // 2)
    plus, minus = 2**m + 1 + t, 2**m + 1 - t
    assert plus * minus == 2 ** (2 * m) + 1 and gcd(plus, minus) == 1
    difference = pratt(plus)
    difference.subtract(pratt(minus))
    maximum = max(abs(k) for k in difference.values())
    if maximum > 1:
        cases["Pratt multiplicity"] += 1
        continue
    ps = {p for p, k in difference.items() if k == 1}
    ms = {p for p, k in difference.items() if k == -1}
    if 5 in ps | ms:
        cases["initial simple 5 conflict"] += 1
        continue
    plus_cofactor = 5 if plus % 5 == 0 else 1
    minus_cofactor = 5 if minus % 5 == 0 else 1
    assert plus_cofactor * minus_cofactor == 5
    positive_cost = sum(v2(p + 1) for p in ps)
    negative_cost = sum(v2(p + 1) for p in ms)
    tp = Fraction(plus, plus_cofactor * 2**positive_cost) * prod(Fraction(p + 1, p) for p in ps)
    tm = Fraction(minus, minus_cofactor * 2**negative_cost) * prod(Fraction(p + 1, p) for p in ms)
    assert tp * plus_cofactor == tm * minus_cofactor
    if tp.denominator != 1 or tm.denominator != 1:
        cases["nonintegral repeated cut"] += 1
        continue
    if min(len(ps), len(ms)) <= 1 and m >= 9:
        cases["narrow adjusted balance"] += 1
        continue
    finite_core.append((int(m), sorted(ps), sorted(ms), int(tp), int(tm)))

terminal = []
for u in range(1, 81, 2):
    for v in range(u, u + 13, 2):
        if gcd(u, v) != 1 or (u * u + 4 * u + 8) // v < 1:
            continue
        if u * v > u * u + 4 * u + 8:
            continue
        if (u * u + 4 * u + 8) % v == 0 and (v * v + 4 * v + 8) % u == 0:
            k = (u * u + v * v + 4 * (u + v) + 8) // (u * v)
            terminal.append((u, v, k))
assert terminal == [(1, 1, 18), (1, 13, 18)]

print("Signed prime index <= 61:", dict(cases))
print("Unexcluded by these filters:", finite_core)
print("Vieta descent minima:", terminal)
