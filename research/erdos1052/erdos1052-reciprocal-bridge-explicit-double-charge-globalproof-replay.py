#!/usr/bin/env python3

from math import isqrt
from collections import Counter


def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def valuation(n: int, p: int) -> int:
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def v2(n: int) -> int:
    return valuation(n, 2)


e = 823
q = 225503
ell1 = 52673
ell2 = 2337020429
ells = (ell1, ell2)

assert all(is_prime_trial(p) for p in (q, ell1, ell2))
assert ell1 % 3 == ell2 % 3 == 2
assert len({q, ell1, ell2}) == 3

# The fixed bridge occurrence is exact.
assert pow(13, e, q) == q - 1
assert pow(13, 2 * e, q) == 1
assert pow(13, 2, q) != 1
assert (pow(13, e, q * q) + 1) % q == 0
assert (pow(13, e, q * q) + 1) % (q * q) != 0

# Standalone replay of the exact ten-row ledger used for saturation.  The
# feeder fills the only missing 3^5*29 input of the nine-row SCC.
rows = {
    3: 14,
    29: 3,
    5: 5,
    271: 1,
    16493: 1,
    17: 1,
    2749: 1,
    11: 1,
    521: 1,
    q: 1,
}
successors = {
    3: {2: 1, 5: 1, 29: 1, 16493: 1},
    29: {2: 1, 3: 2, 5: 1, 271: 1},
    5: {2: 1, 3: 1, 521: 1},
    271: {2: 4, 17: 1},
    16493: {2: 1, 3: 1, 2749: 1},
    17: {2: 1, 3: 2},
    2749: {2: 1, 5: 3, 11: 1},
    11: {2: 2, 3: 1},
    521: {2: 1, 3: 2, 29: 1},
    q: {2: 5, 3: 5, 29: 1},
}
assert all(is_prime_trial(p) for p in rows)
supplied = Counter()
for p, exponent in rows.items():
    factors = successors[p]
    product = 1
    for r, multiplicity in factors.items():
        product *= r**multiplicity
        if r != 2:
            supplied[r] += multiplicity
    assert p**exponent + 1 == product
assert Counter(rows) - supplied == Counter({q: 1})
assert not (supplied - Counter(rows))
# The bridge row adds no collision to the other nine already full columns.
assert all(pow(13, e, b) != b - 1 for b in rows if b != q)
supplied[q] += 1  # the exact bridge occurrence checked above
assert supplied == Counter(rows)
assert sum(factors.get(2, 0) for factors in successors.values()) == 18

# Both explicit factors occur exactly once in the omitted cyclotomic factor.
for ell in ells:
    assert pow(13, e, ell) == ell - 1
    assert (pow(13, e, ell * ell) + 1) % ell == 0
    assert (pow(13, e, ell * ell) + 1) % (ell * ell) != 0
    assert pow(13, 2 * e, ell) == 1
    assert pow(13, 2, ell) != 1

assert (13**e + 1) % (2 * q * ell1 * ell2) == 0

# Orders used for the saturated-column phase exclusions.
assert pow(ell1, 1, 3) != 1 and pow(ell1, 2, 3) == 1
assert pow(ell1, 2, 5) == 4 and pow(ell1, 4, 5) == 1
assert pow(ell1, 8, 17) == 16 and pow(ell1, 16, 17) == 1

assert pow(ell2, 1, 3) != 1 and pow(ell2, 2, 3) == 1
assert pow(ell2, 14, 29) == 28 and pow(ell2, 28, 29) == 1
assert pow(ell2, 260, 521) == 520 and pow(ell2, 520, 521) == 1

# Exact binary orders.  Dividing by every prime divisor rules out a smaller
# order.  Trial primality above makes the ambient group orders legitimate.
o1 = 6584
assert o1 == 2**3 * 823
assert pow(2, o1, ell1) == 1
assert pow(2, o1 // 2, ell1) != 1
assert pow(2, o1 // 823, ell1) != 1

o2 = ell2 - 1
assert o2 == 2**2 * 823 * 709909
assert is_prime_trial(823) and is_prime_trial(709909)
assert pow(2, o2, ell2) == 1
for p in (2, 823, 709909):
    assert pow(2, o2 // p, ell2) != 1
assert v2(o1) == 3 and v2(o2) == 2

base_output = 3**5 * 29
assert base_output == 7047
output = base_output * ell1 * ell2
assert output == 867470739618684699

# Mandatory factor 7 and exact thresholds for one copy of each new factor.
assert (13**e + 1) % 7 == 0
assert (13**e + 1) % 49 != 0
assert 13**18 < 2**8 * output < 13**19
assert e * 7 * output >= 3 * 17 * 13**17
assert e * 7 * output < 3 * 18 * 13**18


def simple_seven_threshold(m1: int, m2: int) -> int:
    out = base_output * ell1**m1 * ell2**m2
    h = 1
    while 13**h <= 2**8 * out:
        h += 1
    return h


def repeated_seven_threshold(m1: int, m2: int) -> int:
    out = 7 * base_output * ell1**m1 * ell2**m2
    h = 1
    while e * out >= 3 * h * 13**h:
        h += 1
    return h


best = None
for m1 in range(1, 5):
    for m2 in range(1, 3):
        hs = simple_seven_threshold(m1, m2)
        hr = repeated_seven_threshold(m1, m2)
        exterior = (4 - m1) + (2 - m2)
        candidate = (min(hs, hr) + exterior, m1, m2, hs, hr, exterior)
        if best is None or candidate < best:
            best = candidate

assert best == (22, 1, 1, 19, 18, 4)

print("reciprocal bridge explicit double charge replay: ok")
