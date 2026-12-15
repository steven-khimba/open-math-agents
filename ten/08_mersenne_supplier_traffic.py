"""Experiment 8: traffic into simple Mersenne terminal columns."""

from collections import Counter, defaultdict
from sympy import isprime, primerange


INDICES = [r for r in primerange(3, 32) if isprime(2**r - 1)]
MERSENNES = {r: 2**r - 1 for r in INDICES}


def valuation_of_power_plus_one(p: int, e: int, q: int) -> int:
    value = pow(p, e) + 1
    out = 0
    while value % q == 0:
        value //= q
        out += 1
    return out


rows = []
target_counts = Counter()
multi = []
for p in primerange(3, 5000):
    for e in range(1, 64, 2):
        hits = []
        for r, q in MERSENNES.items():
            if pow(p, e, q) == q - 1:
                v = valuation_of_power_plus_one(p, e, q)
                hits.append((r, v))
                target_counts[r] += 1
                order = next(d for d in range(1, e + 1)
                             if e % d == 0 and pow(p, d, q) == q - 1)
                assert e // order % 2 == 1
                assert (2 ** (r - 1) - 1) % order == 0
        if hits:
            rows.append((p, e, hits))
            if len(hits) >= 2:
                multi.append((p, e, hits))

assert rows
assert all(e % 2 == 1 for _, e, _ in rows)
compatible_multi = [row for row in multi if all(v == 1 for _, v in row[2])]

print("indices", INDICES)
print("source_rows", len(rows))
print("targets", dict(target_counts))
print("multi_target_rows", len(multi))
print("maximum_targets_one_row", max(map(lambda row: len(row[2]), rows)))
print("capacity_compatible_multi_rows", len(compatible_multi))
print("maximum_capacity_compatible_targets",
      max(map(lambda row: len(row[2]), compatible_multi)))
print("first_multi_rows")
for row in multi[:20]:
    print(row)

# Even exponents cannot supply an odd-index Mersenne prime.  Check the full
# experimental rectangle as a regression for the order proof.
for p in primerange(3, 5000):
    for e in range(2, 64, 2):
        assert all(pow(p, e, q) != q - 1 for q in MERSENNES.values())
print("even_exponent_hits 0")
