#!/usr/bin/env python3
"""Replay the explicit Fermat-origin-to-reciprocal-block path certificates."""

from sympy import factorint, isprime, n_order


Q = 225503
P = 230915071
R = 58652428033
E = 9775404672
A = 8200
E_65537 = 14663107008
A_65537 = 8208

BLOCK = (3, 5, 29, 271, 16493, 17, 2749, 11, 521, Q)
PATH_COLUMNS = (127, P, Q)


def valuation_of_plus(base: int, exponent: int, prime: int) -> int:
    """Return v_prime(base**exponent + 1), using modular powers only."""
    value = 0
    modulus = prime
    while (pow(base, exponent, modulus) + 1) % modulus == 0:
        value += 1
        modulus *= prime
    return value


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


assert all(isprime(x) for x in (127, 257, 65537, Q, P, R))
assert factorint(R + 1) == {2: 1, 127: 1, P: 1}
assert factorint(P + 1) == {2: 10, Q: 1}
assert factorint(127 + 1) == {2: 7}
assert factorint(Q + 1) == {2: 5, 3: 5, 29: 1}

order = n_order(257, R)
assert order == 19550809344 == 2 * E
assert factorint(order) == {2: 8, 3: 1, 11: 1, 2314253: 1}
assert factorint(E) == {2: 7, 3: 1, 11: 1, 2314253: 1}
assert pow(257, E, R) == R - 1
assert valuation_of_plus(257, E, R) == 1

# The 257 row hits no occupied block/path column other than its intended R.
for column in BLOCK + PATH_COLUMNS:
    assert (pow(257, E, column) + 1) % column != 0

order_65537 = n_order(65537, R)
assert order_65537 == 29326214016 == 2 * E_65537
assert factorint(order_65537) == {2: 7, 3: 2, 11: 1, 2314253: 1}
assert factorint(E_65537) == {2: 6, 3: 2, 11: 1, 2314253: 1}
assert pow(65537, E_65537, R) == R - 1
assert valuation_of_plus(65537, E_65537, R) == 1
for column in BLOCK + PATH_COLUMNS:
    assert (pow(65537, E_65537, column) + 1) % column != 0

assert A == 2**3 * 5**2 * 41
assert valuation_of_plus(2, A, 257) == 1

# The binary row supplies 257, but none of the already occupied downstream
# columns.  R itself is included here because it is filled by 257^E.
for column in BLOCK + (R, 127, P, Q):
    assert (pow(2, A, column) + 1) % column != 0

assert A_65537 == 2**4 * 3**3 * 19
assert valuation_of_plus(2, A_65537, 65537) == 1
for column in BLOCK + (R, 127, P, Q):
    assert (pow(2, A_65537, column) + 1) % column != 0

# Exact displayed dyadic costs and the available global cost budget.
assert v2(pow(257, E, 8) + 1) == 1
assert v2(pow(65537, E_65537, 8) + 1) == 1
displayed_cost = 1 + 1 + 7 + 10 + 5 + 13
assert displayed_cost == 37
assert displayed_cost < A + 1 == 8201
assert displayed_cost < A_65537 + 1 == 8209

# The source group and the nine-row SCC give s**d_s > 2**36.
assert 257**4 <= 2**36 < 257**5
assert 65537**2 <= 2**36 < 65537**3

# The existing group-size estimate e < 3*d*s**d/O with O >= 7047
# rules out every d <= 5 at 257 and every d <= 2 at 65537.
assert 3 * 5 * 257**5 < E * 7047
assert 3 * 2 * 65537**2 < E_65537 * 7047

print("Explicit Fermat-to-reciprocal path replay passed.")
