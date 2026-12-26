"""Finite exact checks for UnitExponent and SeedWeights."""
from itertools import combinations
from math import prod, log2
from fractions import Fraction as Q
from sympy import primerange, isprime, factorint

def val(x):
    return (x & -x).bit_length()-1

ordinary=exceptional=order=0
for l in primerange(3,20000):
    h=val(l-1)
    for t in primerange(2,161):
        k=t+h
        if not isprime(k) or pow(2,k-1,l)!=1:
            continue
        order+=1
        d=(2**(k-1)-1)//l
        assert d%(1<<h)==(1<<h)-1
        if d<2*(1<<h)-1:
            assert (t,k,l) in [(2,3,3),(3,5,5)]
            exceptional+=1
        else:
            assert 7*l<2*(1<<t)
            ordinary+=1
assert exceptional==2
exps=[2,3,5,7,13,17,19,31,61,89,107,127]
binary=0
for size in (2,4,6):
    for I in combinations(exps,size):
        t=I[0]
        A=1+sum(I)
        p=2*prod(2**i-1 for i in I)-1
        assert p%8==1 and val(p-1)==t+1
        for l in primerange(3,100):
            k=t+val(l-1)
            if k in I or k not in exps or pow(2,k-1,l)!=1:
                continue
            F=(p**l+1)//(p+1)
            assert val(F-1)==k
            ratio=Q(F,2**((l-1)*A))
            assert (1-Q(1,2**k))/2 < ratio < 1-Q(4,3*2**k)
            binary+=1

def part(x):
    return x>>val(x)

def price(q,e):
    if q<25:
        return q
    if e==1:
        b=part(q+1)
        if b==1:
            return 1
        if b==3:
            return 9
    return 25
def light(x):
    return prod(min(r,25)**e if r<25 else 1 for r,e in factorint(x).items())
costs=0
C=prod(q+1 for q in primerange(3,127))
for q in primerange(3,5000):
    for e in range(1,15):
        H=part(q**e+1)
        allowance=q+1 if q<127 else 1
        credit=light(H) if H<25 else 1
        assert price(q,e)**e<=allowance*H*credit
        costs+=1
print(dict(order=order,ordinary=ordinary,exceptional=exceptional,binary=binary,
           costs=costs,C=C,log2C=log2(C)))
assert binary and ordinary
