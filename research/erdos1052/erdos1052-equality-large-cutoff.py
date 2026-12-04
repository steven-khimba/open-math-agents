"""Finite arithmetic for the 2t+2 equality exclusion."""
from fractions import Fraction as Q
from math import factorial, isqrt

# Small depths do not require a prime-pair wheel.
harmonic = Q(0)
for z in range(1, 227):
    harmonic += Q(1, z)
    t = z // 2 - 1
    if z % 2 == 0 and 4 <= t <= 112:
        m = 2**t
        assert harmonic / 12 + Q(z, 4*m) < Q(1, 2) - Q(1, 4*m)

# Exact rational exponential bounds used in partial summation.
e_partial = sum(Q(1, factorial(j)) for j in range(13))
e_upper = e_partial + Q(1, factorial(13)) * Q(14, 13)
assert e_partial > Q(1000, 368)
assert e_upper < Q(1000, 367)
first_window = 163000
assert e_upper**12 < first_window
scale = 10**12
reciprocal_ceilings = [0] + [(scale + k - 1) // k for k in range(1, first_window + 1)]
primes = [p for p in range(5, 130) if all(p % q for q in range(2, isqrt(p) + 1))]
initial_wheel = [p for p in primes if p <= 43]
period = 27720
assert all(pow(2, period, p) == 1 for p in initial_wheel)
assert period % 3 == 0
seen = {4}
residues = [4]
for n in residues:
    for child in ((2*n) % period, (3*n) % period):
        if child not in seen:
            seen.add(child)
            residues.append(child)
assert len(residues) == 302
initial_bound = 0
three_bound = 0
for n in residues:
    t = n - 1
    alive = bytearray(b'\x01') * (first_window + 1)
    alive[0] = 0
    for p in initial_wheel:
        inverse = pow(6 * pow(2, t, p), -1, p)
        for residue in ((-inverse) % p, (-inverse * pow(2, -1, p)) % p):
            alive[residue::p] = b'\x00' * (((first_window - residue) // p) + 1)
    weighted_count = sum(x for x, bit in zip(reciprocal_ceilings, alive) if bit)
    initial_bound = max(initial_bound, weighted_count)
    if n % 3 == 0:
        three_bound = max(three_bound, weighted_count)
assert initial_bound < 2908 * scale // 1000
assert three_bound < 2086 * scale // 1000

wheel_sizes = [7, 8, 9, 10, 11, 11, 12, 13, 14, 15, 15, 16, 17, 18, 19, 20, 20, 21, 22, 23, 24, 25, 26]
densities = [Q(1)]
for p in primes:
    densities.append(densities[-1] * Q(p - 2, p))
for initial, end, wheel_at_end, max_t in [(2908, 29, 21, 2**38), (2086, 35, 26, 2**48)]:
    reciprocal_e_upper = Q(368, 1000)
    midpoint = sum(
        densities[k] + 3**k * reciprocal_e_upper**j * Q(633, 1000)
        for j, k in enumerate(wheel_sizes[:end - 12], 12)
    )
    endpoint = densities[wheel_at_end] + 3**wheel_at_end * reciprocal_e_upper**end
    cutoff_tail = (2*max_t + 2) * reciprocal_e_upper**end
    total = Q(initial, 1000) + midpoint + endpoint + cutoff_tail
    assert total / 12 + Q(228, 4*2**113) < Q(1, 2) - Q(1, 2**115)
    print(max_t, float(total))
