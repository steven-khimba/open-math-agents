"""Finite models exercising the exact comparisons, not asymptotic constants."""
from fractions import Fraction
from itertools import combinations
from math import gcd
from random import Random

def order(g):
    v=1
    x=2
    while x!=1:
        x=2*x%g
        v+=1
    return v

cases=nonunits=0
for g in range(5001,14000,2):
    # Synthetic small ratios with 2^u d = A mod g.
    # A,d<=9. For i=0,1 and z=0 the raw bound 9^4 may
    # exceed g, so choose the exact safe circular radius.
    if g<=9**4:
        continue
    v=order(g)
    f={}
    x=1
    for u in range(v):
        for d in (3,5,7,9):
            A=x*d%g
            if 0<A<d and A%2:
                b=Fraction(A,d)
                assert f.setdefault(u,b)==b
                nonunits+=gcd(d,g)>1
        x=2*x%g
    if not f:
        continue
    base=min(f,key=f.get)
    pts=sorted((u+i*base)%v for u in f for i in (0,1))
    gaps=[y-x for x,y in zip(pts,pts[1:]+[v+pts[0]])]
    assert min(gaps)>0 and 2**min(gaps)*9**4>=g
    sums={}
    for u in f:
        for w in f:
            assert sums.setdefault(u+w,f[u]*f[w])==f[u]*f[w]
    cases+=1
print('circles',cases,'nonunit entries',nonunits)
assert cases and nonunits

rng=Random(1052)
checks=0
for s in range(1,10):
    for m in range(1,min(4,s)+1):
        for _ in range(35):
            pts=set(tuple(rng.randint(-1,1) for i in range(s)) for j in range(25))
            shifts=list(combinations(range(s),m))
            images={tuple(x+3*(i in S) for i,x in enumerate(v)) for S in shifts for v in pts}
            assert len(images)==len(shifts)*len(pts)
            checks+=1
print('disjoint cube tests',checks)
