"""Finite checks for ReturnPeriod and TwoGeneration. Not asymptotic proofs."""
from math import log, sqrt, gcd, prod
from fractions import Fraction
from random import Random
from collections import Counter
from sympy import factorint

periods=runs=windows=0
for r in (3,5,7,11):
    for D in range(2,450):
        if gcd(r,D)!=1: continue
        residues=[1]
        while residues[-1]*r%D!=1:
            residues.append(residues[-1]*r%D)
        T=len(residues)
        n=1
        while r**n<D: n+=1
        digits=[z*r//D for z in residues]
        used=set()
        seen=set()
        for j,z in enumerate(residues):
            word=tuple(digits[(j+i)%T] for i in range(n))
            assert word not in seen
            seen.add(word)
            if z%r==0: continue
            assert digits[j-1]!=0
            k=0
            while z*r**(k+1)<D:
                pos=(j+k)%T
                assert not digits[pos] and pos not in used
                used.add(pos)
                k+=1
            runs+=bool(k)
        assert len(used)==digits.count(0)
        windows+=T
        periods+=1
print('Periods, disjoint nonempty runs, distinct windows within periods:',periods,runs,windows)

# Arbitrary labelled directed multigraph with two sources, including loops
# and overlaps. Incoming edges cannot exceed available copies.
rng=Random(1052)
overlap=cycles=0
for trial in range(5000):
    vertices=range(2,12)
    f={v:rng.randrange(1,9) for v in vertices}
    labels=[(rng.randrange(12),v) for v in vertices for _ in range(rng.randrange(f[v]+1))]
    n=Counter(v for p,v in labels if p<2)
    use=Counter()
    for p,v in labels:
        use[v]+=1 if p<2 else Fraction(n[p],f[p])
        if p==v and n[p]: cycles+=1
        if p>=2 and n[p] and n[v]: overlap+=1
    assert all(use[v]<=f[v] for v in vertices)
print('5000 fractional allocations, overlapping recipients and used loops:',overlap,cycles)
checks=0
for f in range(1,51):
    for x in range(1,151):
        for l in range(1,51):
            y=(f-1)*x+min(x,l)
            assert y+min(y,l)>=f*min(x,2*l)
            checks+=1
print('Local cost inequalities:',checks)
for n in (6,60,90,87360,146361946186458562560000):
    powers={int(p):int(p)**int(f) for p,f in factorint(n).items()}
    assert prod(x+1 for x in powers.values())==2*n
    for p,x in powers.items():
        if p<=3: continue
        labels=prod(y+1 for q,y in powers.items() if q>3)
        assert labels%(x*p)!=0
        assert gcd(labels,x)*gcd((powers[2]+1)*(powers[3]+1),x)==x
        if (powers[2]+1)%p and (powers[3]+1)%p: assert labels%x==0
        if x==p and (powers[3]+1)%p==0: assert labels%p
print('Exact unitary identities and copy availability on all five known examples')
w=sqrt(.75)
B=((w-.75)**2/.5+1-w-log(2/(1+w)))/2
x=(sqrt(5)-1)/2
assert x*x*(1-x)/(2*(1+x))<B
steps=100000
area=0
for i in range(steps):
    u=(i+.5)/steps
    v=max(.75,u*u)
    area+=max(0,u-v)/(1-v)/(2*steps)
assert abs(area-B)<1e-9
print('Long-period integral, excess coefficient, joint coefficient:',B,2*(1-B),sqrt(2)-1.5*B)
