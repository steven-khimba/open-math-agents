"""Finite bookkeeping tests. No use of asymptotic bounds at small X."""
from fractions import Fraction as F
from math import isqrt,prod,factorial
from collections import defaultdict
if not __debug__: raise RuntimeError('Assertions required')
assert F(1,2)-F(2,9)-F(9600,200000)>F(22,100)
assert F(22,100)/11/26>F(1,1400)
assert F(1,1400)-F(1,2000)>F(1,5000)
assert sum(F(25,2)**i/factorial(i) for i in range(40))>225000
assert 1+F(1,20)<F(11,10)
U=2**18
spf=list(range(U+2))
for p in range(2,isqrt(U+1)+1):
    if spf[p]==p:
        for x in range(p*p,U+2,p):
            if spf[x]==x:spf[x]=p
def factors(x):
    while x>1:
        yield spf[x]
        x//=spf[x]
checks=0
for i in range(3,10):
    T=2**i
    V=T*T
    P=[p for p in range(T,V) if spf[p]==p]
    links=defaultdict(list)
    for p in P:
        f=list(factors(p+1))
        assert prod(f)==p+1
        for q in set(f):
            # A narrower window for finite controls
            if q>=T and p**11<=q**20 and q**10<=p**9:
                links[q].append(p)
    for m in (1,2,4,8):
        selected={p for p in P if len(links[p])<=m}
        for q in selected:
            assert sum(p in selected for p in links[q])<=m
        lhs=sum(F(1,p) for ps in links.values() for p in ps)
        sources=sum(F(1,p) for p in P if p not in selected)
        targets=sum(F(1,p) for q,ps in links.items() if q not in selected for p in ps)
        sparse=sum(F(m,q) for q in links if q in selected)
        assert lhs<=sources+targets+sparse
        checks+=1
print(checks,'weighted incidence checks and rational constants passed')
