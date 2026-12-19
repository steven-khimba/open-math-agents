"""Numerical checks in the unpaired weighted calculation."""
from fractions import Fraction as F
from itertools import product
P=2**38
H=sum(F(1,j) for j in range(1,150))
assert H<6
assert F(150,P**2-1)+F(2,P**2)+H/(P-1)+H/(2**57-1)<F(1,4*10**10)
assert P-1==(2**19-1)*(2**19+1) and P-3+1+F(1,80)<P
for fork in (False,True):
    for n in range(8,10):
        k=n-1-int(fork)
        extra=min(sum(i*z for i,z in enumerate(bits)) for bits in product(range(2),repeat=k) if all(x+y for x,y in zip(bits,bits[1:])))
        raw=n*(n-1)//2+extra+(2*(n-2) if fork else n-1)
        print('fork' if fork else 'chain',n,extra,raw)
        if n==8 and not fork:
            assert raw-6>=38
        else:assert raw-(n-1)>=38
