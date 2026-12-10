#!/usr/bin/env python3
"""Replay the initial-Fermat forced charge for the exact two-arm seed."""

from math import gcd, lcm


R = 62069243950889103039311262804606973
S = 8791025312717602813
EXPECTED_A = 7578504093243195190575464619488215413826836578638962


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


u = (R - 1) // 2
v = (S - 1) // 2
a = lcm(u, v)
assert a == EXPECTED_A
assert gcd(u, v) == 18
assert valuation(a, 2) == 1

# The initial Fermat divisor at every even exponent and its residue modulo 3.
for exponent in range(2, 1001, 2):
    t = valuation(exponent, 2)
    k = 1 << t
    fermat = (1 << k) + 1
    assert (exponent // k) % 2 == 1
    assert pow(2, exponent, fermat) == fermat - 1
    assert fermat % 3 == 2

# Exact initial layer and seed valuation in the common two-arm exponent.
assert a % 4 == 2
assert pow(2, a, 5) == 4
assert pow(2, a, 25) == 4  # 2^a + 1 has exactly one copy of 5.
assert (a // 2) % 5 != 0

# The visible arm, rather than the binary seed, has already filled simple 3.
assert 383 + 1 == (1 << 7) * 3
assert pow(2, a, 383) != 382

# Odd powers of a 2 mod 3 witness supply 3; even powers do not.
for exponent in range(1, 102):
    successor = pow(5, exponent, 3) + 1
    assert (successor % 3 == 0) == (exponent % 2 == 1)

# Every permitted even exponent has a nontrivial odd successor part, away
# from 3.  The minimum case creates 13.
assert (5**2 + 1) // 2 == 13
for exponent in range(2, 102, 2):
    odd_part = (5**exponent + 1) // 2
    assert odd_part > 1 and odd_part % 2 == 1 and odd_part % 3 != 0

print("initial Fermat divisibility checked for every even a <= 1000")
print("exact common phase: v2(a)=1, F_1=5")
print("seed valuation at 5: 1")
print("visible supplier 383 -> 3: exact")
print("completion forces even repeated 5 plus another boundary arm or charge")
