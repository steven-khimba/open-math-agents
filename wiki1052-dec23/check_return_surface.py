"""Finite local controls, with no assertion of a numerical Vojta threshold."""
from itertools import product, combinations
from math import prod
from collections import Counter
import sympy as sp

counts=Counter()

# Integer accounting when no seed pays into the selected subset.
for n in (6,60,90,87360,146361946186458562560000):
    ex=sp.factorint(n)
    a=ex[2]
    X={p:p**e for p,e in ex.items()}
    S=set(sp.factorint(2**a+1))
    T=set(ex)-S-{2}
    val=lambda p: ((X[p]+1)&-(X[p]+1)).bit_length()-1
    assert all(val(p)<=2 for p in S)
    c=sum(val(p) for p in S)
    allowed=[r for r in T if all((X[q]+1)%r for q in S)]
    for k in range(len(allowed)+1):
        for R in combinations(allowed,k):
            m=prod(X[r] for r in R)
            target=2**(a+1-c)*m
            shifted=prod(X[v]+1 for v in T)
            assert shifted%target==0
            assert shifted<=2*prod(X[v] for v in T)
            assert n*2**c>=2**(3*a)*m
            counts['subset identities']+=1
            if R:
                counts['nonempty subsets']+=1

# Examples of the intersection bound. M=-(I+weighted graph Laplacian).
for d in range(1,5):
    for w in (1,2,3):
        for n in product(range(7),repeat=d):
            c=[(3*i+w)%5 for i in range(d)]
            y=[c[i]-n[i]+w*sum(n[j]-n[i] for j in range(d) if abs(i-j)==1)
               for i in range(d)]
            assert sum(a*b for a,b in zip(n,y))==sum(a*b-a*a for a,b in zip(n,c))-w*sum((a-b)**2 for a,b in zip(n,n[1:]))
            if all(not a or b>=0 for a,b in zip(n,y)):
                assert sum(a*a for a in n)<=sum(b*b for b in c)
                counts['admissible pole vectors']+=1
            counts['pole vectors']+=1

# Euler spectral projections on factors of (1+t^(Nb)).
t=sp.Symbol('t')
for N in range(1,5):
    for b in range(1,7):
        factors=[sp.Poly(sp.cyclotomic_poly(d,t),t,domain=sp.QQ) for d in sp.divisors(2*N*b) if N*b%d]
        for k in range(len(factors)+1):
            for part in combinations(factors,k):
                y=prod(part,start=sp.Poly(1,t,domain=sp.QQ))
                z=prod((f for f in factors if f not in part),start=sp.Poly(1,t,domain=sp.QQ))
                assert (y*z).as_expr()==1+t**(N*b)
                assert y.nth(0)*z.nth(0)==1
                for (i,),c in y.terms():
                    u=y
                    for (j,),_ in y.terms():
                        if i!=j:
                            u=(u.diff()*sp.Poly(t,t,domain=sp.QQ)-u.mul_ground(j)).mul_ground(sp.Rational(1,i-j))
                    assert u.as_expr()==c*t**i
                    counts['Euler projections']+=1
                counts['factor pairs']+=1
print(dict(counts))
