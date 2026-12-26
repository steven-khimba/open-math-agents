"""Finite controls for IteratedCubicDescent. No asymptotic inference."""
from fractions import Fraction as Q
from math import ceil, log2, sqrt
from sympy import factorint

r = Q(2, 3)
levels = cases = 0
for l in range(10, 10001):
    k = ceil(sqrt(2*l/log2(1.5)))
    assert 2**(l+1)*2**(k*(k+1)//2) < 3**(k*(k+1)//2)
    levels += 1
for k in range(1,151):
    for i in range(k):
        assert r**(k-1-i)/r**(k-i) == Q(3,2)
        cases += 1
print(levels, 'terminal scales and',cases,'error multipliers')
def split(x):
    v = (x&-x).bit_length()-1
    return v, x>>v
count = 0
for p in range(3,20000,4):
    v,d = split(p+1)
    for q in factorint(p*p-p+1):
        u,D = split(q+1)
        assert u <= 100*(1+log2(d)+(1+v/u)*log2(D))
        count += 1
print(count,'local divisibility comparisons')
for n in (6,60,90,87360,146361946186458562560000):
    f = factorint(n)
    a = f.pop(2)
    Y = 2**a+1
    B = {p for p in f if p%4==3 and Y%p}
    U = set(f)-B
    Jprod = Gprod = Hprod = 1
    for p in U:
        Hprod *= p**f[p]
        if f[p]%2:
            Jprod *= p**f[p]
    corrections = Q(1)
    dyadic = 0
    for p in B | {p for p in U if f[p]%2}:
        x = p**f[p]
        v,h = split(x+1)
        dyadic += v
        corrections *= Q(x+1,x)
        for q,e in factorint(h).items():
            if q in U:
                Gprod *= q**e
    assert Hprod % (Y*Gprod)==0
    assert Jprod*corrections == 2**dyadic*Gprod
print('five exact supply balances passed')
