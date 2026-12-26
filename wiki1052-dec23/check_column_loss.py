"""Exact periodic column and two-step checks. Standard Python."""
from fractions import Fraction as F
from collections import Counter
from math import gcd,prod
if not __debug__: raise RuntimeError("Enable assertions")
c=Counter()
for q in range(3,500,2):
    if len({pow(2,j,q) for j in range(1,q)})!=q-1: continue
    for z in range(1,q):
        i=next(i for i in range(1,q) if pow(2,i,q)==z)
        assert F(1,2**i)>=F(1,2**(q-1))
        c['targets']+=1
    c['primitive primes']+=1
for S,q,extras in [((),3,()),((5,),3,(7,)),((3,),5,()),((3,7),5,(11,)),((3,5),11,()),((3,5),13,(17,))]:
    M=q*prod(S)
    states=[x for x in range(M) if gcd(x,M)==1]
    weights={1:F(1)}
    for b in (2,)+S+extras:
        t=1
        while pow(b,t+1,M)!=b%M:t+=1
        nxt=Counter()
        for x,w in weights.items():
            if b!=2:nxt[x]+=w
            for i in range(1,t+1):nxt[x*pow(b,i,M)%M]+=w*F(b**(t-i),b**t-1)
        weights=nxt
    delta=F(1,2**(q-1))
    norm=prod(F(b,b-1) for b in extras)
    cols=Counter()
    hit=Counter()
    for x in states:
        for o,w in weights.items():
            y=(o*x-1)%M
            cols[y]+=w
            if (x+1)%q==0:hit[y]+=w
    for y in states:
        assert cols[y]==(0 if (y+1)%q==0 else norm)
        assert cols[y]==0 or hit[y]>=norm*delta
        assert norm*(cols[y]-hit[y])<=norm**2*(1-delta)
        c['full columns']+=1
print(dict(c))
