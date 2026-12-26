"""Finite local tests for the derivative estimate in Balanced8.
Use a divisor t=0, T = c(t)+t^k Y, A=t^a and roots
r_i=c(t)+b_i t^j_i. Y is transcendental. Work in a Laurent
polynomial ring by storing the exponents of t,Y as a pair.
"""
from collections import defaultdict
from random import Random

def product(f, g):
    h = defaultdict(int)
    for (i,j), x in f.items():
        for (u,v), y in g.items():
            h[i+u,j+v] += x*y
    return {key:value for key,value in h.items() if value}

def ord_t(f):
    return min(i for i,j in f)

rng=Random(1052)
trials=equal=critical=unit=0
for d in range(1,11):
    for _ in range(250):
        k,a=rng.randint(-6,6),rng.randint(-10,10)
        roots=rng.sample([(i,j) for i in range(-7,8) for j in (-3,-2,-1,1,2,3)],d)
        Q={(a,0):1}
        for i,j in roots:
            Q=product(Q,{(k,1):1,(i,0):-j})
        DY={(i,j-1):v*j for (i,j),v in Q.items() if j}
        q=ord_t(Q)
        R=ord_t(DY)-q
        F=d*(ord_t(DY)-k)-a
        assert q==a+sum(min(k,i) for i,j in roots)
        assert R>=0 and d*R>=F-(d-1)*q
        assert max(0,F)<=d*R+(d-1)*max(q,0)
        trials+=1
        equal+=d*R==F-(d-1)*q
        critical+=F>0
        unit+=q==0
print(trials,"vertical charts,",equal,"equalities,",critical,"positive F orders,",unit,"unit q")
