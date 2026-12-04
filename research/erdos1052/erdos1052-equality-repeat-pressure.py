"""Exact lower bounds on repeated sites in a closed high equality set."""
from fractions import Fraction as Q

# For t >= 113, the discarded k >= (2M-1)/3 and the repeated/
# large-row abundance all cost less than this in normalized reciprocal units.
minimum_weight = 6 - Q(1, 10**20)
m = 2**113
z = 228
assert Q(3*(z+1), m) + Q(3*z, 2*m-1) < 6 - minimum_weight

# Pure-halving chains keep oddpart(k) fixed. For an odd part d, sum a
# geometric progression over residue-permitted dyadic powers.
for exponent_period, primes, necessary_sites in [(4, (5,), 1472), (8, (5, 17), 3521)]:
    assert all(pow(2, exponent_period, p) == 1 for p in primes)
    weights = []
    for d in range(1, 20000, 2):
        numerator = sum(
            2**(exponent_period-j) for j in range(exponent_period)
            if all((1 + 3*d*2**j) % p and (1 + 6*d*2**j) % p for p in primes)
        )
        weights.append(Q(numerator, d*(2**exponent_period-1)))
    weights.sort(reverse=True)
    selected = weights[:necessary_sites-1]
    assert Q(2, 20001) < selected[-1]
    assert sum(selected) < minimum_weight
    print('repeat destinations at least', necessary_sites)

# For a wheel cutoff U, each odd part contributes at most 2/U from its
# dyadic powers beyond U, even if all later prime pairs are allowed.
cutoff = 10_000_000
scale = 10**14
cases = [
    (12, (5, 7, 13), 1_944_503),
    (24, (5, 7, 13, 17, 241), 5_575_336),
    (36, (5, 7, 13, 19, 37, 73, 109), 7_430_965),
]
for divisor_of_n, primes, necessary_sites in cases:
    assert all(pow(2, divisor_of_n, p) == 1 for p in primes)
    alive = bytearray(b'\x01')*(cutoff+1)
    alive[0] = 0
    for p in primes:
        for residue in ((-pow(3,-1,p)) % p, (-pow(6,-1,p)) % p):
            alive[residue::p] = b'\x00' * (((cutoff-residue)//p)+1)
    numerator = sum((scale+k-1)//k for k in range(1, cutoff+1) if alive[k])
    upper = Q(numerator, scale) + Q(2*(necessary_sites-1), cutoff)
    assert upper < minimum_weight
    print(divisor_of_n, 'repeat destinations at least', necessary_sites)
