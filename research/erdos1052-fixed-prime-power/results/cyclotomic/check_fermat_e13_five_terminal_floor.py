"""Rule out charged pure Fermat terminal roots below the five-leaf cutoff."""

from math import gcd, prod

CUTOFF = 1120000000000000000
CORE_PRODUCT = prod((5, 7, 13, 17, 19, 103, 617, 398581))

for height in range(40, 59):
    modulus = 2 ** (height + 2)
    tested = 0
    survivors = []
    for multiplier in range(1, (CUTOFF - 1) // modulus + 1):
        candidate = 1 + modulus * multiplier
        if candidate % 3 != 2 or gcd(candidate + 1, CORE_PRODUCT) != 1:
            continue
        tested += 1
        if pow(2, 2**height, candidate) == candidate - 1:
            survivors.append(candidate)
    assert not survivors, (height, survivors)
    print(height, "admissible residue candidates", tested, "survivors", len(survivors))
