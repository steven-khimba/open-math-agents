"""Finite exact controls for the reverse transition argument."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd,lcm,prod
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
c=Counter()
for p in (3,5,7,11,13,17,19):
    for bits in range(1,1<<(p//2)):
        A={j for j in range(1,p) if bits & (1<<(min(j,p-j)-1))}
        if p-1 in A:continue
        for a in range(1,p):
            B={sgn*a*(x+1)%p for x in A for sgn in (1,-1)}
            assert len(B)>len(A)
            c['strict expansions']+=1
# Direct summation of all letters for a finite selection of alphabets.
# At modulus 3*5*17 etc use order periods on the entire residue ring.
for S,ell in [((),3),((3,),5),((5,),17),((3,5),17),((7,),5)]:
    M=ell*prod(S)
    D=lcm(*(s-1 for s in S))
    assert pow(2,D,ell)==ell-1
    units=[z for z in range(M) if gcd(z,M)==1]
    weight={1:F(1)}
    for b in (2,)+S:
        t=1
        while pow(b,t+1,M)!=b%M:t+=1
        new=Counter()
        for x,w in weight.items():
            if b!=2:new[x]+=w
            for i in range(1,t+1):
                new[(x*pow(b,i,M))%M]+=w*F(b**(t-i),b**t-1)
        weight=new
    totals=Counter()
    for x in units:
        for o,w in weight.items():totals[(x*o-1)%M]+=w
    for y in units:
        assert totals[y]==int((y+1)%ell!=0)
        c['exact columns']+=1
    good={y for y in units if (y+1)%ell==0}
    for _ in range(ell):
        good.update((o*x-1)%M for x in list(good) for o in weight if gcd(o*x-1,M)==1)
    assert good==set(units)
    c['alphabets']+=1
# For fixed ordered odd parts, dyadic scales give a disjoint grid.
for k in range(1,5):
    for parts in product((1,3,5),repeat=k):
        intervals=[]
        for exps in product(range(1,5),repeat=k):
            m=1
            base=F(0)
            for t,b in zip(exps,parts):
                base+=F(1,m)
                m*=b<<t
            intervals.append((base+F(1,m),base+F(2,m)))
        intervals.sort()
        assert all(x[1]<=y[0] for x,y in zip(intervals,intervals[1:]))
        c['separated intervals']+=len(intervals)
print(dict(c))
