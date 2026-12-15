#!/usr/bin/env python3

"""Exact replay for the cofactor-parity third charge.

This deliberately does not construct or factor the 3027-bit residual.
The existence of its 2 mod 3 prime factor is the written elementary parity
argument.  Here we check all finite arithmetic imported by that argument and
the resulting conservative complete-group thresholds.
"""

from math import isqrt


def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def valuation_mod_power(base: int, exponent: int, prime: int) -> int:
    """Return v_prime(base**exponent+1), using bounded modular powers."""
    valuation = 0
    modulus = prime
    while (pow(base, exponent, modulus) + 1) % modulus == 0:
        valuation += 1
        modulus *= prime
    return valuation


source = 13
source_exponent = 823
q = 225503
ell1 = 52673
ell2 = 2337020429
ell3_lower = 3293
known = (q, ell1, ell2)

assert all(is_prime_trial(prime) for prime in known)
assert all(prime % 3 == 2 for prime in known)
assert all(valuation_mod_power(source, source_exponent, prime) == 1 for prime in known)

# F=(13^823+1)/14 is 1 mod 3.  Dividing its three known 2 mod 3
# factors leaves residue 2 mod 3.
assert source % 3 == 1
assert (source + 1) % 3 == 2
assert (pow(source, source_exponent, 4) + 1) % 4 == 2
f_mod_3 = ((pow(source, source_exponent, 3) + 1) * pow(source + 1, -1, 3)) % 3
assert f_mod_3 == 1
residual_mod_3 = f_mod_3
for prime in known:
    residual_mod_3 = residual_mod_3 * pow(prime, -1, 3) % 3
assert residual_mod_3 == 2

# Any selected residual prime ell3=2 mod 3 has order 1646, hence is
# 1646*k+1 with k=2 mod 3.  The smallest positive possible k is 2.
order = 2 * source_exponent
assert order == 1646 and order % 3 == 2
assert 2 * order + 1 == 3293
assert 3293 == 37 * 89
assert 5 * order + 1 == 8231
assert pow(source, 217, 16493) == 1
assert all(pow(source, 217 // prime, 16493) != 1 for prime in (7, 31))
assert pow(source, source_exponent, 16493) != 16492

# Exhaust every possible congruence candidate through k=2,000,000.  No
# primality screen is needed: checking composite candidates as well only
# makes the exclusion stronger.
k_bound = 2_000_000
congruence_hits = []
for k in range(2, k_bound + 1, 3):
    candidate = order * k + 1
    if pow(source, source_exponent, candidate) == candidate - 1:
        congruence_hits.append((k, candidate))
assert congruence_hits == [(32, ell1), (137, q), (1419818, ell2)]
assert order * k_bound + 1 == 3292000001
ell3_lower = order * k_bound + 2

base_output = 3**5 * 29
assert base_output == 7047


def simple_seven_threshold(m1: int, m2: int, m3: int) -> int:
    output = base_output * ell1**m1 * ell2**m2 * ell3_lower**m3
    height = 1
    while source**height <= 2**8 * output:
        height += 1
    return height


def repeated_seven_threshold(m1: int, m2: int, m3: int) -> int:
    output = 7 * base_output * ell1**m1 * ell2**m2 * ell3_lower**m3
    height = 1
    while source_exponent * output >= 3 * height * source**height:
        height += 1
    return height


conservative_output = base_output * ell1 * ell2 * ell3_lower
assert conservative_output == 2855713676559651508345369398
assert source**26 < 2**8 * conservative_output < source**27
assert source_exponent * 7 * conservative_output >= 3 * 26 * source**26
assert source_exponent * 7 * conservative_output < 3 * 27 * source**27
assert simple_seven_threshold(1, 1, 1) == 27
assert repeated_seven_threshold(1, 1, 1) == 27

best = None
for m1 in range(1, 5):
    for m2 in range(1, 3):
        for m3 in range(1, 3):
            simple_height = simple_seven_threshold(m1, m2, m3)
            repeated_height = repeated_seven_threshold(m1, m2, m3)
            exterior = max(0, 4 - m1) + max(0, 2 - m2) + max(0, 2 - m3)
            candidate = (
                min(simple_height, repeated_height) + exterior,
                m1,
                m2,
                m3,
                simple_height,
                repeated_height,
                exterior,
            )
            if best is None or candidate < best:
                best = candidate

assert best == (32, 1, 1, 1, 27, 27, 5)

print(
    "cofactor parity: residual is 2 mod 3, so a further ell3=2 mod 3 "
    "exists; bounded congruence replay gives ell3>3292000001"
)
print("third charge: H>=27 and H+d1+d2+d3>=32")
