"""Exact controls for the saturated direct odd-origin reduction.

Run from the research root:
    python3 experiments/w9_direct_odd_saturation.py
"""

from math import gcd


def multiplicative_order(base, modulus):
    assert gcd(base, modulus) == 1
    value = 1
    for exponent in range(1, modulus):
        value = value * base % modulus
        if value == 1:
            return exponent
    raise AssertionError("order not found")


def v_p(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def is_prime(value):
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


# Cohn's exceptional X^2 + 1 = 2Y^h instance.
p, q, f, h = 13, 239, 2, 4
assert q**f + 1 == 2 * p**h
assert multiplicative_order(p, q) == 238
assert 119 * 2 == 238

# A direct q-factor in p^e+1 forces 119 | e.  Since 7 | p+1,
# odd LTE then supplies an extra copy of 7 beyond the baseline copy.
for e in (119, 3 * 119, 5 * 119):
    assert pow(p, e, q) == q - 1
    assert v_p(p**e + 1, 7) == v_p(p + 1, 7) + v_p(e, 7) >= 2

# The non-exceptional h=2 endpoint is exactly the negative Pell equation.
assert 7**2 + 1 == 2 * 5**2
assert 41**2 + 1 == 2 * 29**2

# Controls for the Pell residue split.  The q=1 example does not satisfy
# the required odd direct exponent (its character is -1); under that
# extra direct-supply condition the proof forces the opposite character.
for p, q in ((29, 41), (5, 7)):
    assert q**2 + 1 == 2 * p**2
    assert multiplicative_order(q, p) == 4
assert pow(29, 20, 41) == 40
assert pow(5, 3, 7) == 6
# Thus this raw Pell pair is screened out before the q=1 residue branch:
# its p is 5 mod 8 rather than the required 1 mod 8.
assert 29 % 8 == 5 and 41 % 4 == 1
assert 5 % 8 == 5 and 7 % 4 == 3

# All positive solutions q^2 - 2p^2 = -1 are generated from (1, 1) by
# multiplication by 3+2*sqrt(2).  The width-nine least-base bound is
# p <= 10^13.  This exact scan therefore covers every Pell endpoint of
# the saturated direct odd branch.
bound = 10**13
q, p = 1, 1
pell_prime_pairs = []
while True:
    q, p = 3 * q + 4 * p, 2 * q + 3 * p
    if p > bound:
        break
    assert q * q + 1 == 2 * p * p
    if is_prime(p) and is_prime(q):
        pell_prime_pairs.append((p, q))

assert pell_prime_pairs == [
    (5, 7),
    (29, 41),
    (44_560_482_149, 63_018_038_201),
]

# The q == 1 mod 4 pairs have the wrong quadratic character for an odd
# direct exponent p^e == -1 (mod q).  The remaining pair has order six;
# hence its direct exponent is a multiple of three, which doubles the
# baseline 3-adic valuation by LTE.
for p, q in pell_prime_pairs[1:]:
    assert q % 4 == 1 and p % 8 == 5
    assert pow(p, (q - 1) // 2, q) == q - 1
assert multiplicative_order(5, 7) == 6
for e in (3, 9, 15):
    assert pow(5, e, 7) == 6
    assert v_p(5**e + 1, 3) == 1 + v_p(e, 3) >= 2

print("direct odd saturation controls passed")
