"""Exclude charged Fermat terminals through the largest replayed band."""

from math import gcd, prod
from sys import argv

DEFAULT_FLOOR = 619772115526903589
floor = int(argv[1]) if len(argv) > 1 else DEFAULT_FLOOR
CORE_PRODUCT = prod((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917))
# Any candidate requiring 139 also requires 5 and 7 via 139+1=140.
# Both primes have fixed-core suppliers.
FORBIDDEN_PRODUCT = CORE_PRODUCT * 139
counts = []
for t in range(50, floor.bit_length() - 2):
    candidates = [
        p for p in range(1 + 2**(t + 2), floor + 1, 2**(t + 2))
        if p % 3 == 2 and gcd(p + 1, CORE_PRODUCT) == 1
    ]
    hits = [p for p in candidates if pow(2, 2**t, p) == p - 1]
    assert all(gcd(p + 1, FORBIDDEN_PRODUCT) != 1 for p in hits), (t, hits)
    if hits:
        print("rejected by a forced descendant", t, hits)
    counts.append(len(candidates))
print("charged terminal candidates by height", counts)
if floor == DEFAULT_FLOOR:
    assert counts == [26, 13, 7, 3, 1, 1, 1, 0]
