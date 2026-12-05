"""Exact congruence certificate for binary prime-chain prefixes."""

from math import gcd


BITS_PER_BLOCK = 256
MODULUS = 3 * 5 * 7 * 11 * 13

zero_states = [2 * residue % MODULUS for residue in range(MODULUS)]
one_states = [(state - 1) % MODULUS for state in zero_states]
one_allowed = [gcd(state, MODULUS) == 1 for state in one_states]

counts = [1] * MODULUS
for _ in range(BITS_PER_BLOCK):
    next_counts = []
    for zero_state, one_state, allowed in zip(zero_states, one_states, one_allowed):
        count = counts[zero_state]
        if allowed:
            count += counts[one_state]
        next_counts.append(count)
    counts = next_counts

maximum = max(counts)
assert maximum == 1339633389047985309182030
assert maximum**25 < 2 ** (8 * BITS_PER_BLOCK)
print(f"Maximum admissible {BITS_PER_BLOCK}-bit words per state: {maximum}")
print("Certified one-chain dimension below 8/25 and three-chain dimension below 24/25.")
