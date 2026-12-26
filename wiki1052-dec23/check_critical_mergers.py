"""Finite local verifications only, not proofs of asymptotic bounds."""
from math import gcd,prod,log
from collections import defaultdict
from itertools import combinations
from sympy import n_order, Poly, symbols, factor_list
from random import Random
from fractions import Fraction

triangles=nonzero=ratios=0
for b in range(10,220,2):
    if b%3==0: continue
    for M in (2,4,6,9,12):
        D=b//gcd(M,b)
        orbit=int(n_order(3,D))
        y_by_h={h:y for y in range(1,D+1) for h in range(1,60)
                if (pow(3,h,b)*(M*y-1)-1)%b==0}
        by_gap=defaultdict(set)
        for i,j in combinations(y_by_h,2):
            by_gap[j-i].add((y_by_h[i],y_by_h[j]))
        for k,points in by_gap.items():
            points=sorted(points)[:6]
            for (a,c),(d,e) in combinations(points,2):
                assert (a-d-pow(3,k,D)*(c-e))%D==0
                sub=D//gcd(c-e,D)
                assert sub>1 and int(n_order(3,sub))*gcd(c-e,D)>=orbit
                ratios+=1
            for (a,c),(d,e),(u,v) in combinations(points,3):
                det=(d-a)*(v-c)-(e-c)*(u-a)
                assert det%D==0
                nonzero+=bool(det)
                triangles+=1
assert nonzero and ratios
print('Affine pairs, triangles, nondegenerate triangles:',ratios,triangles,nonzero)

# Exact path charging with cycles and several sources.
rng=Random(1052)
for trial in range(250):
    f={v:rng.randrange(1,8) for v in range(1,13)}
    edges=[(rng.randrange(13),v) for v in f for _ in range(f[v])]
    used=defaultdict(Fraction)
    for start,(p,v) in enumerate(edges):
        if p: continue
        i=start
        weight=Fraction(1)
        for step in range(50):
            used[i]+=weight
            v=edges[i][1]
            weight/=f[v]
            choices=[j for j,(s,t) in enumerate(edges) if s==v]
            if not choices: break
            i=rng.choice(choices)
    assert all(v<=1 for v in used.values())
print('Fractional path graphs through up to 50 steps:',trial+1)

X=symbols('X')
count=0
for m in range(1,11):
    for p in (2,3,5,7):
        for j in range(m):
            factors=[f for f,e in factor_list(1+p**j*X**m)[1]]
            for mask in range(1,2**len(factors)):
                F=prod(f for i,f in enumerate(factors) if (mask>>i)&1)
                F=F*F.subs(X,0)
                assert F.subs(X,0)==1
                for a in range(1,6):
                    for k in (1,2,3):
                        assert Poly(F**k+a**k,X).is_sqf
                        count+=1
print('Squarefree scaled shifts with unit numerator:',count)
