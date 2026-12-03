from fractions import Fraction
from functools import cache
from math import factorial, isqrt, prod

from check_isolated_three_charge_cap import allowed_charge_starts


assert 41**7 < 2**41
assert Fraction(1, 7) > Fraction(2, 41)
assert 540 * (1 + Fraction(41, 7)) <= 91 * 41
assert Fraction(540, 7) < 91
assert sum(Fraction(7**k, factorial(k)) for k in range(11)) > Fraction(91 * 41, 4)
assert Fraction(43, 12) / 40 == Fraction(43, 480)
assert Fraction(1, 123) < Fraction(43, 480)

neutral_cap = Fraction(4, 3) * Fraction(64, 51) * Fraction(256, 243) * Fraction(64, 63)
neutral_cap /= 1 - Fraction(8, 3 * (2**13 - 2))
upper_gain = neutral_cap / (1 - Fraction(43, 480))
lower_gain = 2 / ((1 + Fraction(1, 256)) * (1 + Fraction(1, 113)) * (1 + Fraction(1, 41**2)))
assert upper_gain < lower_gain
print('Exact upper gain:', upper_gain)
print('Exact lower gain:', lower_gain)
print('All uniform high-height constants verified.')


@cache
def neutral_path_cap(p, depth):
    generic = Fraction(p + 1, p - 1)
    if depth == 0:
        return generic
    continuation = 1 + Fraction(2, 14*p - 2)
    for multiplier in (2, 8):
        label = multiplier * p - 1
        if all(label % divisor for divisor in range(2, min(101, isqrt(label)) + 1)):
            continuation = max(continuation, neutral_path_cap(label, depth - 1))
    return min(generic, Fraction(p + 1, p) * continuation)


starting_caps = {p: neutral_path_cap(p, 6) for p in (7, 31, 127)}
assert starting_caps == {7: Fraction(56, 45), 31: Fraction(224, 213), 127: Fraction(112, 111)}
refined = Fraction(4, 3) * prod(starting_caps.values()) / (1 - Fraction(8, 3*(2**13 - 2)))
assert 37**7 < 2**37 and Fraction(1, 7) > Fraction(2, 37)
assert 540 * (1 + Fraction(37, 7)) <= 92 * 37 and Fraction(540, 7) < 92
assert sum(Fraction(27, 4)**k / factorial(k) for k in range(16)) > 851
assert Fraction(1, 111) < Fraction(7, 72)
assert refined / (1 - Fraction(7, 72)) < 2 / ((1 + Fraction(1, 256)) * (1 + Fraction(1, 113)) * (1 + Fraction(1, 37**2)))
print('Refined neutral cap gives the uniform bound from q=37.')

log_two_bound = Fraction(25, 36)
assert sum(log_two_bound**k / factorial(k) for k in range(5)) > 2
log_gap_lower = {}
for q, required_gap in (
    (37, Fraction(1, 9)),
    (257, (Fraction(5, 4) + Fraction(121, 3) * log_two_bound) / 256),
):
    lower_gain = 2 / (
        (1 + Fraction(1, 256)) * (1 + Fraction(1, 113)) * (1 + Fraction(1, q**2))
    )
    x = lower_gain / refined - 1
    assert 0 < x < 1
    log_gap_lower[q] = x - x**2 / 2 + x**3 / 3 - x**4 / 4
    assert log_gap_lower[q] > required_gap
assert 257 < 2**9 and Fraction(3, 4) * 10 * 2**118 < 2**121

sieve_primes = (5, 7, 11, 13, 17)
period = prod(sieve_primes)
scale = 2**40
first_block_sum = 0
survivors = 0
for index in range(period):
    label = (4 + 6*index)*257 - 1
    if all(label % divisor for divisor in sieve_primes):
        survivors += 1
        first_block_sum += (2*scale + label - 2) // (label - 1)
assert survivors == prod(divisor - 1 for divisor in sieve_primes)
later_blocks = (10*2**229 + survivors - 1) // survivors
log_later_blocks_bound = later_blocks.bit_length() * log_two_bound
log_sieved_charge_bound = Fraction(first_block_sum, scale) + (
    Fraction(survivors, 3*257*period) * (1 + log_later_blocks_bound)
)
assert later_blocks.bit_length() == 217
assert log_sieved_charge_bound < log_gap_lower[257]
print('Exponential charge bounds verified, including effective charge 2^229 at q=257.')

cutoff = 100_000
small_sieve = (5, 7, 11, 13, 17, 19, 23, 29, 31)
for q in (7, 11, 13, 17, 19, 23, 29, 31):
    charge_count = 180 + (q**180).bit_length() - 1
    starts = allowed_charge_starts(q, cutoff)[:charge_count]
    exact_count = len(starts)
    first = 2*q - 1 if q % 3 == 1 else 4*q - 1
    step = 6*q
    label = first + step * ((cutoff - first)//step + 1)
    while len(starts) < charge_count:
        if all(label % prime or label == prime for prime in small_sieve):
            starts.append(label)
        label += step
    upper = refined / starting_caps.get(q, 1) * prod(Fraction(p + 1, p - 1) for p in starts)
    lower = 2 / ((1 + Fraction(1, 256)) * (1 + Fraction(1, 113)) * (1 + Fraction(1, q**2)))
    assert upper < lower
    print(q, 'excluded up to effective charge 180', 'exact starting labels', exact_count,
          'charged count bound', charge_count)
