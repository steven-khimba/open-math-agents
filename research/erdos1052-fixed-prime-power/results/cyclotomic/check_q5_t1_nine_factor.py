"""Verify the high binary-charge cutoff when 9 divides the odd binary part."""

from fractions import Fraction
from math import isqrt, prod


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def normalized_gain(j):
    power = 5**j
    return Fraction(power, 1 << (power.bit_length() - 1))


binary_labels = (3, 7, 11, 13, 19, 37, 109)
core_labels = (79, 157, 313)
assert all(prime(p) for p in (*binary_labels, *core_labels))
assert 4**9 + 1 == 5 * 13 * 37 * 109
assert (13 + 1, 37 + 1, 109 + 1, 11 + 1) == (2 * 7, 2 * 19, 2 * 5 * 11, 4 * 3)
assert (7 + 1, 19 + 1, 3 + 1) == (8, 4 * 5, 4)
assert 5**4 + 1 == 2 * 313
assert (313 + 1, 157 + 1, 79 + 1) == (2 * 157, 2 * 79, 16 * 5)
binary_gain = prod(Fraction(p + 1, p) for p in binary_labels)
core_gain = prod(Fraction(p + 1, p) for p in core_labels)
assert binary_gain == normalized_gain(3) / (1 + Fraction(1, 2**18))
assert core_gain == Fraction(320, 313)
assert core_gain > 1 + Fraction(1, 2**18)
residual = 2 / (binary_gain * core_gain)
assert residual < 1 + Fraction(1, 623)
assert [
    j for j in range(3, 556)
    if binary_gain <= normalized_gain(j) <= 2 / core_gain
] == [3, 149]

chain = (246241, 123121, 61561, 30781, 15391, 13)
assert pow(4, 27, chain[0]) == chain[0] - 1
assert all(prime(p) for p in chain)
assert all((p + 1) % r == 0 for p, r in zip(chain, chain[1:]))
assert 4**5 + 1 == 25 * 41 and prime(41) and 41 % 3 == 2
assert [ell for ell in range(5, 41) if prime(ell) and ell % 8 in (1, 3)] == [11, 17, 19]
for ell, p in ((11, 397), (17, 137), (19, 229)):
    assert prime(p) and p not in binary_labels and p <= 623
    assert pow(4, ell, p) == p - 1

delta = Fraction(1, 2**20) + Fraction(1, 2**41)
gains = {j: normalized_gain(j) for j in range(1, 148)}
assert min(gains.values()) * 2 / (1 + delta) > residual
assert max(gains.values()) / (2 * (1 - delta)) < 1
assert [j for j, r in gains.items() if r / (1 + delta) <= residual] == [146]
assert 2 / (1 + delta) > residual
assert (146 - 1) + 146 > 149 - 3
assert (5**3).bit_length() - 1 == 1 + 1 + 4
assert binary_gain * core_gain * (1 + Fraction(1, 2**18)) * (1 + Fraction(1, 5**4)) == 2
print('9 | a/2: binary charges 3 and 149; extra positive adjusted charge 146')
print('only a=18, e=4 at v2(e)=2 and w<=555')
