"""Evaluate the return polynomial at zero on actual and synthetic sublayers."""
from layer_check import trace
from replay import factor
from math import prod
from collections import Counter

def check(q,e,cut=None):
    if cut is None:
        raw=trace(q,q**e+1,set())[0]
        cut={p for p,a in raw.items() if a>1}
    def zero(N):
        fac=factor(N)
        j=fac.pop(q,0)
        B=2**fac.pop(2)
        assert B>=2
        for p in list(fac):
            if p in cut: B*=p**fac.pop(p)
        assert all(a==1 for a in fac.values())
        children=[zero(p+1) for p in fac]
        z=(0 if j else B*prod(x[0] for x in children))-1
        U=B*prod(x[1] for x in children)
        s=1+sum(x[2] for x in children)
        charged=bool(j or any(x[3] for x in children))
        assert abs(z)<U
        if charged: assert abs(z)*2**s<=U*(2**s-1)
        return z,U,s,charged
    stats=Counter()
    for t in range(2,e+1):
        if e%t or (e//t)%2==0: continue
        _,A,c,j,V=trace(q,q**t+1,cut)
        z,U,s,charged=zero(q**t+1)
        assert z%q==0 and z%2 and U==2**c*V and s<=c
        assert q<=abs(z)<U and charged==bool(j)
        if charged: assert abs(z)<=U-V
        stats['sublayers']+=1
        if t-j==1: stats['net_one']+=1
        if j: stats['returns']+=1
    return stats

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('actual',check(3,2,{3})+check(5,4,{5}))
    total=Counter()
    for q in range(3,240,2):
        if factor(q)!={q:1}: continue
        for e in range(2,28):
            if q**e>10**12: break
            total.update(check(q,e))
    print('synthetic',total)
