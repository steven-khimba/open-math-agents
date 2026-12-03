"""Check finite residue inputs to the neutral-descent obstruction."""

from math import gcd, isqrt, lcm


ROWS = (
    (17, 9, 11, 5),
    (17, 10, 11, 5),
    (23, 11, 13, 3),
    (41, 20, 11, 5),
    (41, 20, 13, 3),
    (41, 20, 19, 3),
)


def power_order(z, modulus):
    assert gcd(z, modulus) == 1
    return next(i for i in range(1, modulus) if pow(z, i, modulus) == 1)


for q, height, modulus, excluded_cofactor in ROWS:
    exponent = 2**height
    assert {pow(2, i, modulus) for i in range(modulus - 1)} == set(range(1, modulus))
    assert modulus - 2 <= height
    value = pow(q, exponent, modulus)
    inverse_two = pow(2, -1, modulus)
    seed_odd_part = (value + 1) * inverse_two % modulus
    assert seed_odd_part not in (0, 1)
    period = power_order(value, modulus)
    for m in range(1, lcm(2, excluded_cofactor, period), 2):
        if m % excluded_cofactor:
            assert (pow(value, m, modulus) + 1) * inverse_two % modulus not in (0, 1)
    exceptional = []
    for depth in range(modulus - 1):
        possible_root = 1 + 2**depth * (modulus - 1)
        if (possible_root - 1) % (2 * exponent):
            continue
        exceptional.append(possible_root)
        assert pow(q, exponent, possible_root) != possible_root - 1
        if any(possible_root % d == 0 for d in range(2, isqrt(possible_root) + 1)):
            continue
        z = pow(q, exponent, possible_root)
        p_order = power_order(z, possible_root)
        for m in range(1, lcm(2, excluded_cofactor, p_order), 2):
            if m % excluded_cofactor:
                assert pow(z, m, possible_root) != possible_root - 1
    print(q, height, "modulus", modulus, "odd seed residue", seed_odd_part,
          "last forced event depth", modulus - 3, "exceptional roots checked", exceptional,
          "denied odd-cofactor divisor", excluded_cofactor)


for depth in range(11):
    precision = 20 - depth
    r = pow(41**2, -1, 2**precision)
    valuation_pattern = []
    for _ in range(4):
        shift = ((r + 1) & -(r + 1)).bit_length() - 1
        assert shift < precision
        valuation_pattern.append(shift)
        r = (r + 1) >> shift
        precision -= shift
    assert valuation_pattern == [1, 1, 1, 4]
assert (2 * 41**2 - 2) % 2**11 != 0
print("41 height 20 core charge at most 2 forces a fork by depth 13")
