#!/usr/bin/env python3
"""Exact checks for compatible binary phases of a reciprocal sink."""

from math import gcd, lcm

from sympy import factorint, isprime, n_order, primerange


def valuation(value: int, prime: int) -> int:
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def two_valuation(value: int) -> int:
    return valuation(value, 2)


def half_order(prime: int) -> int | None:
    order = int(n_order(2, prime))
    return order // 2 if order % 2 == 0 else None


# Check the common-phase criterion exhaustively for small prime pairs and
# phases through two periods of their least common multiple.
primes = list(primerange(3, 100))
for index, q1 in enumerate(primes):
    b1 = half_order(q1)
    for q2 in primes[index + 1:]:
        b2 = half_order(q2)
        predicted = b1 is not None and b2 is not None and (
            two_valuation(b1) == two_valuation(b2)
        )
        if b1 is None or b2 is None:
            observed = False
        else:
            bound = 2 * lcm(2 * b1, 2 * b2)
            observed = any(
                pow(2, exponent, q1) == q1 - 1
                and pow(2, exponent, q2) == q2 - 1
                for exponent in range(1, bound + 1)
            )
        assert observed == predicted, (q1, q2, b1, b2)


# A common phase need not retain the individual minimal valuation.  Here
# b_3=1, b_19=9, so the common-phase quotient contributes two forced copies
# of 3.  This guards the L/b_q term in formula (6a).
assert half_order(3) == 1
assert half_order(19) == 9
assert valuation(2**9 + 1, 3) == 3
for multiplier in range(1, 100, 2):
    exponent = 9 * multiplier
    assert valuation(2**exponent + 1, 3) == 3 + valuation(multiplier, 3)
    assert valuation(2**exponent + 1, 19) == 1 + valuation(multiplier, 19)


p = 3
K = 1
r = 281
d = 140
c = 1
E = 3

assert isprime(r)
assert r % (p ** (K + 1)) == p**K - 1
assert r % 4 == 1
assert n_order(p, r) == 2 * d
assert n_order(2, p) == 2
assert n_order(2, r) == 70
assert gcd(p, d) == gcd(r, E) == 1

assert valuation(p**d + 1, r) == c
assert valuation(r**E + 1, p) == K + 1
assert c < E and K + 1 < d

seed = 2**35 + 1
assert factorint(seed) == {3: 1, 11: 1, 43: 1, 281: 1, 86171: 1}
assert valuation(seed, p) == valuation(seed, r) == 1

for multiplier in range(1, 100, 2):
    exponent = 35 * multiplier
    assert pow(2, exponent, p) == p - 1
    assert pow(2, exponent, r) == r - 1
    assert valuation(2**exponent + 1, p) == 1 + valuation(multiplier, p)
    assert valuation(2**exponent + 1, r) == 1 + valuation(multiplier, r)

assert d - ((K + 1) + 1) == 137
assert E - (c + 1) == 1

print("self-coprime reciprocal seed phases: PASS")
