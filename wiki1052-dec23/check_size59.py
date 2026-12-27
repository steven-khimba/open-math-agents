"""Small exact checks of path pruning in Size59, with arbitrary thresholds."""
from math import gcd,prod
from sympy import factorint
if not __debug__: raise RuntimeError("Enable assertions")
counts=[0]*4
def check(n,Y):
    f=factorint(n)
    m=len(f)
    sig=prod(q**e+1 for q,e in f.items())
    B=n//gcd(sig,n)
    P={q for q,e in f.items() if q>Y and e==1}
    H=prod(q**e for q,e in f.items() if q not in P)
    out={p:[] for p in P}
    for q in P:
        parents=[p for p in P if (p+1)%q==0]
        if parents:out[max(parents)].append(q)
        if len(parents)>1: counts[1]+=1
    D=[p for p in P if len(out[p])>1]
    arrows={p:min(out[p]) for p in P if out[p]}
    starts=P-set(arrows.values())
    counts[0]+=1
    counts[2]+=len(D)
    counts[3]+=sum(B%q==0 for q in starts)
    assert Y**(len(starts)+len(D))<=H*prod(D)*B*(m+1)
    assert n**2*Y**(2*Y+2*len(P))>=Y**(2*m)*prod(P)**2*H
    seen=set()
    for q in starts:
        while True:
            assert q not in seen
            seen.add(q)
            if q not in arrows:break
            q=arrows[q]
    assert seen==P
for n in [*range(2,20001),87360,146361946186458562560000,3*5*29,3*5*11*29*59]:
    for y in (2,4,8):check(n,y)
assert min(counts)>0
print("checks, collisions, branching vertices, unsupported starts:",*counts)
