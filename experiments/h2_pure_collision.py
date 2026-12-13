"""Check the congruence and separation steps, including synthetic pairs."""
from itertools import combinations
from math import gcd, prod
from sympy import primerange


def val(x):
    assert x
    return (x & -x).bit_length()-1


def C(p, l):
    return (p**l+1)//(p+1)


pairs = 0
for l in primerange(3, 110):
    if l%4 != 3:
        continue
    t = val(l+1)
    groups = [s for k in range(4) for s in combinations((2,3,5,7,13,17,19), k)]
    D = [prod(2**i-1 for i in s) for s in groups]
    p = [(d<<t)-1 for d in D]
    values = [C(x,l) for x in p]
    for i,j in combinations(range(len(D)), 2):
        if gcd(D[i], D[j]) != 1:
            continue
        r = 1 if (len(groups[i])+len(groups[j]))%2 else min(groups[i]+groups[j])
        assert val(values[i]-values[j]) == t+r
        if t%2 and D[i]*D[j]%3:
            assert r%2 and (t+r)%2 == 0
        pairs += 1
print(pairs, 'disjoint index pairs')
for p in primerange(3, 500):
    if p%4 != 3:
        continue
    for l in primerange(3, 300):
        if l%4 != 3:
            continue
        i = val(C(p,l)+1)
        if (2**(i-1)-1)%l == 0:
            assert val(p+1) == val(l+1)
print('exponent congruences passed')
