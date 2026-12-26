"""Finite tests for SparseExponentPairs. No test establishes asymptotics."""
from fractions import Fraction
from itertools import combinations
from math import prod, comb
from sympy import factorint, divisors, mobius, totient, n_order, primerange

def strip(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k,x

groups=copies=indices=exceptions=0
for r in (2,3):
    for d in range(2,181 if r==2 else 116):
        w,o=strip(d,2)
        ps=factorint(o)
        if (r==3 and w) or not 1<=len(ps)<=3 or max(ps.values())>1:
            continue
        N=int(totient(2*d))
        assert 35*N>=16*d
        F=prod(Fraction(r**(d//g)+1)**int(mobius(g)) for g in divisors(o))
        assert F.denominator==1 and (r**d+1)%int(F)==0
        u=1
        events=[]
        Q=[]
        for q,f in factorint(int(F)).items():
            if q<=3 or n_order(r,q)!=2*d:
                u*=q**f
                continue
            Q.extend([q]*f)
            t,y=strip(q+1,2)
            v,z=strip(y,3)
            if r==2:
                assert t<=2
                m,h,s=2**(t-1)*z,v,3
            else:
                assert v==0
                m,h,s=z,t-1,2
            D=m*s**h-1
            assert D==(q-1)//2 and D%d==0
            factors=sorted(factorint(D))
            for p in ps:
                assert factors[factors.index(p)]==p
                indices+=1
            copies+=f
        assert u in (1,max(ps))
        exceptions+=int(u>1)
        P=Fraction(u*prod(q+1 for q in Q),r**N)
        events=[(q,Fraction(q+1,q)) for q in Q]
        events+=[(r**(d//g),Fraction(r**(d//g)+1,r**(d//g))**int(mobius(g)))
                 for g in divisors(o) if g>1]
        for x,c in sorted(events):
            if d>=20:
                assert P.denominator%r==0
            P/=c
        assert P==Fraction(r**d+1,r**d)
        groups+=1
print('Cyclotomic groups, exceptional factors, prime copies, recovered indices:',groups,exceptions,copies,indices)
tests=0
for k in range(3,31):
    for small in range(max(3,(k+1)//2),k+1):
        triples={t:(prod(i+7 for i in t)%101) for t in combinations(range(k),3)}
        costs=[min(c for t,c in triples.items() if i in t and all(j<small or i==j for j in t)) for i in range(k)]
        assert sum(costs)*comb(small-1,2)<=3*sum(triples.values())
        tests+=1
print('Restricted partner averages:',tests)
