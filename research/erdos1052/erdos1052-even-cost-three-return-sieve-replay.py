#!/usr/bin/env python3
"""Exact checks for the three-unit return-exponent sieve."""

from sympy import isprime, n_order


A = (2, 3, 6, 7, 8, 11, 12)


def b3(m: int) -> int:
    assert m >= 1
    q, s = divmod(m - 1, 7)
    return 1 + 42 * q * q + 7 * q + 12 * q * s + sum(A[:s])


def survives_5_7(h: int) -> bool:
    return (h == 1 or h % 4 != 1) and h % 6 != 4


def parity_minimum(s: int) -> int:
    odds = list(range(1, 4 * s + 2, 2))
    evens = list(range(2, 4 * s + 3, 2))
    return min(
        sum(odds[:odd_count]) + sum(evens[: 2 * s - odd_count])
        for odd_count in range(0, 2 * s + 1, 2)
    )


for h in range(1, 241):
    assert ((2 * pow(3, h, 5) - 1) % 5 == 0) == (h % 4 == 1)
    assert ((2 * pow(3, h, 7) - 1) % 7 == 0) == (h % 6 == 4)

survivors = [h for h in range(1, 600) if survives_5_7(h)]
for m in range(1, 120):
    assert sum(survivors[:m]) == b3(m)

for s in range(1, 7):
    generic = s * (2 * s + 1)
    assert parity_minimum(s) == generic + (s % 2)

for p in (5, 11, 17, 23, 29, 41):
    assert p % 3 == 2 and isprime(p)
    for h in range(1, 24, 2):
        value = 2 * p**h - 1
        assert value % 3 == 0 and value != 3 and not isprime(value)

p, u, v = 13, 2, 8
x, y = 2 * p**u - 1, 2 * p**v - 1
r = 2 * x * y - 1
assert isprime(x) and isprime(y) and isprime(r)
assert p % 3 == 1 and u % 2 == v % 2

for p, u, v in ((3, 2, 3), (7, 1, 2), (31, 1, 6)):
    x, y = 2 * p**u - 1, 2 * p**v - 1
    r = 2 * x * y - 1
    assert p % 4 == 3 and (u - v) % 2 != 0
    assert isprime(p) and isprime(x) and isprime(y) and isprime(r)
    remainder = r - 1
    valuation = 0
    while remainder % 2 == 0:
        valuation += 1
        remainder //= 2
    assert valuation == 3 and r % p == 1
    order = int(n_order(p, r))
    order_valuation = 0
    while order % 2 == 0:
        order_valuation += 1
        order //= 2
    assert order_valuation <= 2

print("even cost-three return sieve: PASS")
