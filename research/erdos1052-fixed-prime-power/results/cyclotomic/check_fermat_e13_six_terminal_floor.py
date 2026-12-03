"""Verify the charged Fermat terminal floor for the exact-six seed-band proof."""

from math import gcd, prod

FLOOR = 64546654221975470758
CORE_PRODUCT = prod((5, 7, 13, 17, 19, 103, 617, 398581))
WHEEL = prod((5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
              59, 61, 67, 71, 73, 79, 83, 89, 97))

for height in range(40, 64):
    modulus = 2 ** (height + 2)
    assert modulus + 1 > 97
    # r=1+k·modulus is charged precisely when k·modulus=1 mod 3.
    start = pow(modulus, -1, 3)
    checked = 0
    survivors = []
    for multiplier in range(start, (FLOOR-1)//modulus+1, 3):
        candidate = 1 + modulus*multiplier
        if gcd(candidate,WHEEL) != 1 or gcd(candidate+1,CORE_PRODUCT) != 1:
            continue
        checked += 1
        if pow(2,2**height,candidate) == candidate-1:
            survivors.append(candidate)
    assert not survivors, (height,survivors)
    print(height, "admissible residue candidates", checked, "survivors", len(survivors))
assert 2**66+1 > FLOOR
