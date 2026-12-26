"""Finite forest, residue, and affine controls. No test of the external geometry."""
from math import prod
from fractions import Fraction as F
from collections import Counter
from random import Random
from sympy import factorint

r=Random(1052)
tot=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    X={int(v):int(v)**int(e) for v,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    paid={q:[p for p,x in X.items() if not (x+1)%q] for q in X}
    for l in range(1,1+max(x.bit_length() for x in X.values())):
        low={v for v,x in X.items() if v!=2 and x<=2**l}
        C=2*prod((F(X[v],X[v]+1) for v in low),start=F(1))
        for q in low:
            if len(paid[q])!=1:continue
            p=paid[q][0]
            if p not in low:
                assert C.numerator % X[q]==0 and C.numerator % (q*X[q])
                tot['uncancelled whole powers']+=1
            else:
                assert C.numerator%q and C.denominator%q
                tot['cancelled powers']+=1
for trial in range(300):
    m=r.randint(30,150)
    parent=[None]+[None if r.random()<.05 else r.randrange(i) for i in range(1,m)]
    ratio=[r.randrange(1,31) for _ in parent]
    prev=[set() for _ in range(7)]
    for B in (1,3,7,12,18,30):
        children=[[] for _ in parent]
        roots=set(range(m))
        for v,p in enumerate(parent):
            if p is not None and ratio[v]<=B:
                children[p].append(v)
                roots.remove(v)
        depth=[0]*m
        for v in reversed(range(m)):
            depth[v]=max([0]+[depth[w]+1 for w in children[v]])
        for k in range(7):
            V={v for v,h in enumerate(depth) if h>=k}
            assert prev[k]<=V
            prev[k]=V
            branches={v for v in V if len(V.intersection(children[v]))>=2}
            leaves={v for v in V if not V.intersection(children[v])}
            assert len(branches)+len(V&roots)<=len(leaves)
            assert len(leaves)*(k+1)<=m
            tot['restricted forests at depth']+=1
for _ in range(1200):
    # Taylor coefficients through order two for a product of affine functions.
    value,first,second=1,0,0
    slopes=[]
    for j in range(r.randint(1,8)):
        x=r.randrange(3,101)
        p,q=1,0
        y=x
        for _ in range(r.randrange(17)):
            a=r.randrange(2,35)
            p,q=a*p,a*q+1
            y=a*y-1
            assert y==p*x-q
            tot['affine steps']+=1
        assert F(p,y)>=F(1,x)
        v=p*(1 if not j else r.randrange(-9,10))
        slopes.append(F(v,y))
        value,first,second=value*y,first*y+value*v,second*y+2*first*v
    assert F(second,value)-F(first,value)**2==-sum(x*x for x in slopes)
    assert sum(x*x for x in slopes)>=slopes[0]**2>0
    tot['logarithmic second derivatives']+=1
print(dict(tot))
