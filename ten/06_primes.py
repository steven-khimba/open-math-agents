"""Independent integer-compositeness and rational bound check of 06_windows."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path
def possible(n):
    # A failed Fermat congruence proves compositeness. Overretain everything else.
    return all(pow(a,n-1,n)==1 for a in range(2,min(n,12)))
def cells(p):
    stack=[(p,0,0)]
    while stack:
        q,k,h=stack.pop()
        if h==7:
            yield F((p+1)<<k,q),F((p+1)<<k,q-1)
            continue
        yield F((p+1)<<k,q),F((p+1)<<(k+18),(q<<18)-1)
        for u in range(1,19):
            child=(q<<u)-1
            if possible(child):stack.append((child,k+u,h+1))
def merged(intervals):
    res=[]
    for lo,hi in sorted(intervals):
        if res and lo<=res[-1][1]:
            res[-1]=(res[-1][0],max(hi,res[-1][1]))
        else:res.append((lo,hi))
    return res
terminals=[2**e-1 for e in range(3,31) if all((2**e-1)%d for d in range(3,isqrt(2**e-1)+1,2))]
arms=[merged(cells(p)) for p in terminals]+[[(F(1),F(2**31,2**31-2))]]*2
pairs=merged((a*c,b*d) for u,v in combinations(arms,2) for a,b in u for c,d in v)
for branch,scale in [('odd',F(4,3)),('even',F(8,5))]:
    cover=[(l*scale,min(F(2),r*scale)) for l,r in pairs if l*scale<2]
    saved=[tuple(map(F,line.split())) for line in Path(__file__).with_name('06_windows_'+branch+'.txt').read_text().splitlines()]
    assert saved==cover
    length=sum((r-l for l,r in cover),F(0))
    assert length<F(68 if branch=='odd' else 59,10**6)
    print(branch,len(cover),cover[-1][1],float(length))
    # All normalised dyadics with denominator at most 2^26 (a power of two).
    lo=2**26
    kept=[q for l,r in cover for q in range(-(-l.numerator*lo//l.denominator),min(2*lo,1+int(r*lo)))]
    def oddpart(q):return q//(q&-q)
    from math import isqrt
    def prime(q):return q>3 and all(q%d for d in range(3,isqrt(q)+1,2))
    kept=[q for q in kept if prime(oddpart(q))]
    print('grid' ,lo,'coarse candidates',len(kept),flush=True)
    # Refinement of all residual grid points. The coarser cover already
    # verifies which of the small arms can contribute at each point.
    def refine(p,q,k,h):
        if h==12:
            yield F((p+1)<<k,q),F((p+1)<<k,q-1)
            return
        yield F((p+1)<<k,q),F((p+1)<<(k+26),(q<<26)-1)
        for u in range(1,27):
            child=(q<<u)-1
            if possible(child):yield from refine(p,child,k+u,h+1)
    import bisect
    from functools import lru_cache
    @lru_cache(None)
    def deep(i):
        if i>=len(terminals):return arms[i]
        p=terminals[i]
        return merged(refine(p,p,0,0))
    def possible_pair(u,v,t):
        for a,b in u:
            idx=bisect.bisect_right(v,(t/a,F(100)))-1
            if idx>=0 and v[idx][1]*b>=t:return True
        return False
    rem=[]
    for q in kept:
        t=F(q,lo)/scale
        pairs_left=[(i,j) for i,j in combinations(range(len(arms)),2) if possible_pair(arms[i],arms[j],t) and possible_pair(deep(i),deep(j),t)]
        if pairs_left:rem.append((oddpart(q),pairs_left))
    print('remaining',len(rem),rem[:20],flush=True)
