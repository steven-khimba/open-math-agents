"""Check the exact local examples in the uncharged seed-root note."""
from math import isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

assert all(map(prime, (3, 5, 7, 19, 127, 1777)))
assert 1777 + 1 == 2 * 7 * 127
assert 7 + 1 == 2**3 and 127 + 1 == 2**7
assert pow(2, 74, 1777) == 1 and pow(2, 37, 1777) == 1776 and pow(2, 2, 1777) != 1
assert 19 + 1 == 4 * 5 and 5 + 1 == 2 * 3
assert pow(2, 18, 19) == 1 and pow(2, 9, 19) == 18 and pow(2, 6, 19) != 1
print("local seed-root examples verified")
