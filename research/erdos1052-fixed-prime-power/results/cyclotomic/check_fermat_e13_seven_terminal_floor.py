"""Extend the established charged terminal floor for the seven-leaf projection."""

from math import gcd, prod

OLD_FLOOR = 64546654221975470758
FLOOR = 84657701406932872530
CORE_PRODUCT = prod((5,7,13,17,19,103,617,398581))
WHEEL = prod((5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97))

for height in range(40,65):
    modulus=2**(height+2)
    first=(OLD_FLOOR-1)//modulus+1
    last=(FLOOR-1)//modulus
    first+=(pow(modulus,-1,3)-first)%3
    survivors=[]
    checked=0
    for multiplier in range(first,last+1,3):
        q=1+modulus*multiplier
        if gcd(q,WHEEL)!=1 or gcd(q+1,CORE_PRODUCT)!=1:
            continue
        checked+=1
        if pow(2,2**height,q)==q-1:
            survivors.append(q)
    assert not survivors,(height,survivors)
    print(height,"additional residue candidates",checked,"survivors",len(survivors))
assert 2**67+1>FLOOR

# A neutral leaf between the final projection bound and
# the initial bound would have a prime Mersenne exponent.
from math import isqrt

factors = {67:193707721, 71:228479, 73:439, 79:2687}
assert set(factors) == {
    b for b in range(62, 83)
    if all(b%d for d in range(2, isqrt(b)+1))
}
for b, factor in factors.items():
    assert 1 < factor < 2**b-1 and (2**b-1)%factor == 0
