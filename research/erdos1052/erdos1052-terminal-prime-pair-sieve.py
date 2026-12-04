"""Exact arithmetic for the weighted prime-pair sieve in the high-component cut."""
from fractions import Fraction
from math import factorial, gcd, isqrt

small_t_factors = (13, 5, 5, 13, 137, 5, 5, 277, 41, 5, 5, 5581, 13, 5, 5, 13, 181549, 5, 5)
for t, divisor in enumerate(small_t_factors, 4):
    m = 2**t
    candidate = 2*m*m - 2*m + 1
    assert 1 < divisor < candidate and candidate % divisor == 0

cutoff_block = 20
prime_square_sum_upper = sum(
    Fraction(1, n*n) for n in range(5, 6*cutoff_block) if gcd(n, 6) == 1
) + (Fraction(1, cutoff_block**2) + Fraction(1, cutoff_block)) / 18
assert prime_square_sum_upper < Fraction(97, 1000)

small_primes = (5, 7, 11, 13, 17)
period = 120
limit = 163000
scale = 10**12
reciprocal_ceilings = [0] + [(scale + k - 1) // k for k in range(1, limit + 1)]
assert all(pow(2, period, p) == 1 for p in small_primes)
e_partial = sum(Fraction(1, factorial(j)) for j in range(13))
e_upper = e_partial + Fraction(1, factorial(13)) * Fraction(14, 13)
assert e_partial > Fraction(1000, 368)
assert e_upper < min(Fraction(1000, 367), Fraction(2718282, 10**6))
assert e_upper**12 < limit
initial_bound = 0
for t in range(period):
    alive = bytearray(b'\x01') * (limit + 1)
    alive[0] = 0
    for p in small_primes:
        inverse = pow(6 * pow(2, t, p), -1, p)
        for residue in ((-inverse) % p, (-inverse * pow(2, -1, p)) % p):
            alive[residue::p] = b'\x00' * (((limit - residue) // p) + 1)
    initial_bound = max(initial_bound, sum(x for x, bit in zip(reciprocal_ceilings, alive) if bit))
assert initial_bound < 4163 * scale // 1000

primes = [p for p in range(5, 130) if all(p % q for q in range(2, isqrt(p) + 1))]
densities = [Fraction(1)]
for p in primes:
    densities.append(densities[-1] * Fraction(p - 2, p))
wheel_sizes = [7, 8, 9, 10, 11, 11, 12, 13, 14, 15, 15, 16, 17, 18, 19, 20, 20, 21, 22, 23, 24, 25, 26]
mid_bound = sum(
    densities[k] + 3**k * Fraction(368, 1000)**j * Fraction(633, 1000)
    for j, k in enumerate(wheel_sizes, 12)
)
assert mid_bound < Fraction(3428, 1000)

selberg_main = 18 / (Fraction(709, 1000) * Fraction(2, 5) * Fraction(33, 2))
assert selberg_main < Fraction(3847, 1000)
slope = Fraction(2, 45)
anchor = 35 * slope + 1
selberg_error = Fraction(368, 1000)**7 * (5 * anchor**2 + 50 * slope * anchor + 250 * slope**2)
assert selberg_error < Fraction(36, 1000)
assert Fraction(368, 1000)**21 / (Fraction(3, 5) * 6 * 16) < Fraction(1, 1000)
total_upper = Fraction(4163 + 3428 + 3847 + 36 + 1, 1000)
assert 3 * (Fraction(3142, 1000)**2 / 9 - 1) < Fraction(291, 1000)
assert total_upper / 12 + Fraction(47, 4*2**23) < 1 - Fraction(1, 2**24)
print(initial_bound / scale, float(mid_bound), float(selberg_main), float(selberg_error))

for t in range(4, 113):
    M = 2**t
    z = 2*t+2
    harmonic = sum(Fraction(1,i) for i in range(1,z+1))
    assert harmonic/12 + Fraction(z+1, 4*M) < Fraction(1,2)
