"""Uniform outer cover of all two-arm abundance products, no terminal ceiling."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
import importlib
chain=importlib.import_module('06_prime_chain_hyperbola')
def merge(intervals):
    out=[]
    for a,b in sorted(intervals):
        if out and out[-1][1]>=a:out[-1]=(out[-1][0],max(out[-1][1],b))
        else:out.append((a,b))
    return out
@lru_cache(None)
def arm(p,depth,cap):
    nodes=[chain.Cell.node(p,0,0,())]
    for _ in range(depth):
        nodes=[c for n in nodes for c in (chain.split(n,cap) if n.kind=='node' else [n])]
    return merge([((p+1)/c.hi,(p+1)/c.lo) for c in nodes])
assert [p for _,p in chain.mersenne_terminals(30)]==[7,31,127,8191,131071,524287]
for depth,cap in [(1,6),(2,8),(3,10),(4,12),(5,14),(7,18)]:
    # All other terminals >=2^31-1, allow two, deliberately relax distinctness there.
    large=[(F(1),F(2**31,2**31-2))]
    arms=[arm(p,depth,cap) for p in (7,31,127,8191,131071,524287)]+[large,large]
    cover=merge((a*c,b*d) for u,v in combinations(arms,2) for a,b in u for c,d in v)
    print('depth cap',depth,cap,'arm sizes',list(map(len,arms)),'intervals',len(cover))
    for label,A,old in [('odd',F(4,3),F(65536,37179)),('even',F(8,5),F(65536,32805))]:
        windows=[(a*A,min(F(2),b*A)) for a,b in cover if a*A<2]
        upper=windows[-1][1]
        print(label,'upper',upper,float(upper),'previous',float(old),'total length',float(sum(b-a for a,b in windows)))
        if depth>=3:assert upper<old
        if depth==7:
            with open(__file__.replace('.py','_'+label+'.txt'),'w') as f:
                for a,b in windows:print(a,b,file=f)
