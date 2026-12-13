"""Enumerate and test the canonical coefficient product up to an explicit bound."""
import sys
from variable_cusp import *
import twists as T
from excess import patterns
from math import prod
def rankzero(t):
    T.primes=[p for p,e in primepowers(abs(prod(t))) if p!=2]
    for d in T.curves(t):
        T.rank_bounds([d])
        if T.rank[d]==0:return True
    return False
def mw(t,forced):
    b={2:5,3:2,5:1,7:1,11:1,13:1}
    for p in forced:b.setdefault(p,1)
    return solve(t,forced,limit=799,bound=b)
def split(D,omit=()):
    e=next((v for p,v in primepowers(D) if p==2),0)
    odd=[p**v for p,v in primepowers(D) if p!=2]
    if len(odd)==1:
        p,v=next(primepowers(odd[0]))
        if p%16!=1 or v%2==0 or e%2==0:return True
    # n=2^k times odd part; k=e-3 modulo 4. Absorb fourth powers in n.
    j=(e-3)%4
    for where in product(range(3),repeat=len(odd)):
        m,h,w=[prod(x for i,x in zip(where,odd) if i==s) for s in range(3)]
        if any(p%4==3 for p,v in primepowers(w)):continue
        t=((2**j*h)**2,-w,m*m)
        T.primes=[p for p,v in primepowers(D) if p!=2]
        for oddroot in ([False,True] if j else [False]):
            # If W is a fourth power and v2(n)=2, the primitive
            # Pythagorean parameters would have square sum 5 mod 8.
            if w==1 and j==2 and oddroot:
                print('pythagorean',D,t,flush=True)
                continue
            if not T.viable(t,odd_roots=oddroot):continue
            if rankzero(t):continue
            forced={p:i for i,u in enumerate(t) for p,v in primepowers(abs(u)) if p!=2}
            if not oddroot:forced[2]=0
            for p in omit:forced.pop(p,None)
            print('auxiliary',D,t,forced,flush=True)
            if not mw(t,forced):return False
    return True
if __name__=='__main__':
    lower=int(sys.argv[2]) if len(sys.argv)>2 else 1
    T.rank={};rows=[r for r in patterns(int(sys.argv[1])) if r[0]>=lower]
    print('local',len(rows))
    rest=[]
    for D,t in rows:
        if rankzero(t):continue
        if t[1:]==(-1,1):ok=split(D)
        else:
            forced={2:0,**{p:i for i,u in enumerate(t) for p,v in primepowers(abs(u)) if p!=2}}
            ok=mw(t,forced)
        print('verdict',D,t,ok,flush=True)
        if not ok:rest.append((D,t))
    print('unresolved',rest)
