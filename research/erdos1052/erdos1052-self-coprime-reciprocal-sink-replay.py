#!/usr/bin/env python3
"""Exact finite check for the self-coprime reciprocal-sink witness."""

from math import gcd

from sympy import factorint, isprime, n_order


p = 3
K = 1
r = 101
d = 50
c = 1
t = 1
E = p**t

assert all(isprime(q) for q in (p, r))
assert r % (p ** (K + 1)) == p**K - 1
assert r % 4 == 1
assert n_order(p, r) == 2 * d
assert gcd(p, d) == 1
assert gcd(r, E) == 1

assert (p**d + 1) % (2 * r**c) == 0
assert (p**d + 1) % (2 * r ** (c + 1)) != 0
assert (r**E + 1) % (2 * p ** (K + t)) == 0
assert (r**E + 1) % (2 * p ** (K + t + 1)) != 0
assert c < E and K + t < d

F = (p**d + 1) // (2 * r**c)
G = (r**E + 1) // (2 * p ** (K + t))
I = p ** (d - K - t) * r ** (E - c)
O = F * G
assert 2 * O < I < 4 * O
assert 4 * O * p**d * r**E == I * (p**d + 1) * (r**E + 1)
assert gcd(F, G) == 1
assert factorint(G) == {7: 1, 13: 1, 17: 1, 37: 1}

print("self-coprime reciprocal sink witness: PASS")
