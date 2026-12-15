#!/usr/bin/env python3
"""Replay the even primitive-layer cost-three local witness."""

from math import gcd

from sympy import factorint, isprime, n_order


p = 13
alpha = 2
beta = 8
x = 337
y = 1_631_461_441
r = 1_099_605_011_233

order = 45_816_875_468
t = 1
k = 2
n = 67_776_443
d = 11_454_218_867
e = 22_908_437_734

assert x == 2 * p**alpha - 1
assert y == 2 * p**beta - 1
assert r == 2 * x * y - 1
assert all(isprime(z) for z in (p, x, y, r, 7, 229, 42_281))

assert r + 1 == 2 * x * y
assert x + 1 == 2 * p**alpha
assert y + 1 == 2 * p**beta
assert factorint(r + 1) == {2: 1, x: 1, y: 1}
assert factorint(x + 1) == {2: 1, p: alpha}
assert factorint(y + 1) == {2: 1, p: beta}

assert factorint(r - 1) == {2: 5, 3: 1, 7: 1, 13: 2, 229: 1, 42_281: 1}
assert factorint(order) == {2: 2, 7: 1, 13: 2, 229: 1, 42_281: 1}
assert pow(p, order, r) == 1
for prime_divisor in factorint(order):
    assert pow(p, order // prime_divisor, r) != 1
assert n_order(p, r) == order

assert gcd(p, n) == 1 and n % 2 == 1
assert n == 7 * 229 * 42_281
assert d == p**k * n
assert e == 2**t * d == 2**t * p**k * n
assert order == 2 ** (t + 1) * d == 2 * e
assert order % (4 * p) == 0
assert pow(p, e, r) == r - 1

# The source supplies the proposed simple root exactly once.
source_mod_r2 = pow(p, e, r * r)
assert source_mod_r2 != r * r - 1
assert (source_mod_r2 + 1) % r == 0
assert ((source_mod_r2 + 1) // r) % r != 0

# It does not also supply either proposed simple child.
assert n_order(p, x) == 21
assert n_order(p, y) == 38_844_320
assert pow(p, e, x) != x - 1
assert pow(p, e, y) != y - 1

# The three simple rows each cost one and return ten copies without oversupply.
assert all((z + 1) % 2 == 0 and (z + 1) % 4 != 0 for z in (r, x, y))
displayed_return = alpha + beta
assert displayed_return == 10 < e

print("even primitive-layer cost-three witness: PASS")
