"""Exact local arithmetic checks for bounded-endpoint-arm-switches.md."""

from itertools import product
from math import prod


def multiplicative_order_two(modulus):
    residue = 2 % modulus
    order = 1
    while residue != 1:
        residue = 2 * residue % modulus
        order += 1
    return order


# Build positive, bounded-switch remainders without needing prime intermediates.
# These are local affine arithmetic fixtures, not unitary perfect numbers.
checked = 0
for r, s, k, d0 in product((31, 37, 41, 101), (3, 5, 7), range(2, 6), (1, 3, 5)):
    a = 2**k
    for A in range(1, a, 2):
        d1 = a * d0 - s * A
        if not 0 < d1 < min(r, a):
            continue
        u = a * r - A
        ell = multiplicative_order_two(u)
        b = 2**ell
        d2 = d1
        B = d1 * (b - 1) // u
        assert 0 < B < b and B % 2 == 1
        assert b * d1 - d2 == u * B
        v = b * s - B
        reference = r * s - d0
        assert u * s - a * reference == d1
        assert u * v - a * b * reference == d2
        assert b % a == 0
        n, remainder = divmod(A * B - d2, a)
        assert remainder == 0 and n >= 1
        assert a * (d0 * B - n * s) == d1 * B + d2 * s
        assert d0 * d1 * b > a * (r - 1) * s
        checked += 1

# Check the affine product bound and end congruence in every small dimension.
mixed_checked = 0
for m in range(2, 5):
    for roots in product((3, 5, 7), repeat=m):
        X = prod(roots)
        d = X - 1
        for k in product((1, 2, 3), repeat=m):
            a = tuple(2**h for h in k)
            for A in product((1, 3), repeat=m):
                if any(A_i >= a_i for A_i, a_i in zip(A, a)):
                    continue
                e = prod(a_i * r - A_i for a_i, r, A_i in zip(a, roots, A)) - prod(a) * (X - d)
                if not 0 < e:
                    continue
                assert all(A_i * X <= a_i * d * r for A_i, a_i, r in zip(A, a, roots))
                assert prod(A) * X ** (m - 1) <= prod(a) * d**m
                assert (e - (-1)**m * prod(A)) % min(a) == 0
                mixed_checked += 1

print(f'Checked {checked} opposite switches and {mixed_checked} mixed endpoint products.')
