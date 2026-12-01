"""Exact checks for the arbitrary-component seed-resultant lemma."""

from math import gcd

if not __debug__:
    raise RuntimeError("Run without Python optimisation")


def check(z: int, a: int, C: int, M: int, d2: int | None = None) -> None:
    assert pow(2, a, z) == z - 1
    V = (1 << C) * M - z
    assert V > 0
    g = gcd(a, C)
    A, B = a // g, C // g
    assert (pow(V, A, z) - (-1 if B & 1 else 1) * pow(M, A, z)) % z == 0
    if d2 is None:
        d2 = 1
        while pow(2, d2, z) != 1:
            d2 += 1
    assert d2 % 2 == 0
    d = d2 // 2
    assert a % d == 0 and (a // d) & 1
    ratio = V * pow(M, -1, z) % z
    expected_order = d2 // gcd(d2, C)
    assert pow(ratio, expected_order, z) == 1
    print((z, a, C, M, V, A, B, d2, expected_order))


check(1777, 37, 11, 1)
check(19, 9, 3, 3)

P = 43590695573638080439415588968589201150870163335364004020733
a0 = (P - 1) // 2
check(P, a0, 195, 1, P - 1)


# The unique zero-resultant exception.
z, a, C, M, V = 3, 5, 2, 1, 1
g = gcd(a, C)
A, B = a // g, C // g
assert V**A - (-1)**B * M**A == 0
assert pow(2, a, z) == z - 1
assert 1 == 2 // gcd(2, C)  # ord_z(V/M) = 1.

print("component seed-resultant checks passed")
