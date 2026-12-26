"""Exhaustive DAG check and exact reciprocal arithmetic."""
from collections import Counter
from itertools import product
from math import log2
from fractions import Fraction as Q
from functools import lru_cache

stats=Counter()

def test(rows,marks):
    n=len(rows)
    incoming=[{i for i in range(n) if j in rows[i]} for j in range(n)]
    if any(len(incoming[j])>1 and incoming[j]&marks for j in marks): return
    stats['admissible marked ordered DAGs']+=1
    K=[]; chosen={}; depth=[]
    for i,S in enumerate(rows):
        depth.append(1+max([depth[j] for j in S],default=0))
        M=max([K[j] for j in S-marks],default=0)
        if i not in marks:
            K.append(max([K[j] for j in S],default=0)); continue
        marked=sorted(S&marks,key=lambda j:K[j],reverse=True)
        if marked:
            assert incoming[marked[0]]=={i}
            chosen[marked[0]]=i
        j1,j2=([K[j] for j in marked]+[0,0])[:2]
        K.append(max(M+1,j1,j2+1))
    R=[K[chosen[i]]-1 if i in chosen else K[i] for i in range(n)]
    extra=[(rows[chosen[i]]-{i} if i in chosen else set()) for i in range(n)]
    graph=[rows[i]|extra[i] for i in range(n)]
    stats['copied edges']+=sum(map(len,extra))
    for j in range(n):
        assert sum(j in S for S in extra)<=len(incoming[j])
    visiting=set()
    @lru_cache(None)
    def walk(i):
        assert i not in visiting
        visiting.add(i)
        children=[walk(j) for j in graph[i]]
        visiting.remove(i)
        loss=int(i in marks and i not in chosen)
        assert all(R[j]+loss<=R[i] for j in graph[i])
        return (1+max([x for x,y in children],default=0),loss+max([y for x,y in children],default=0))
    assert max(walk(i)[0] for i in range(n))<=2*max(depth)
    assert max(walk(i)[1] for i in range(n))<=max(K)
    leaves=sum(not(rows[i]&marks) for i in marks)
    assert max(K)<=(n-len(marks)+1)*(1+log2(max(1,leaves)))

for n in range(1,6):
    edges=[(i,j) for i in range(n) for j in range(i)]
    for bits in product([0,1],repeat=len(edges)):
        rows=[set() for i in range(n)]
        for (i,j),b in zip(edges,bits):
            if b: rows[i].add(j)
        for mask in range(2**n):
            test(rows,{i for i in range(n) if mask>>i&1})

for h in range(3,24):
    for z in range(2,500):
        p=(2**(h-1))*z-z//2
        assert p>=2**(h-2)*z
        assert Q(z//2,p)<=Q(1,2**(h-1))
        if p**3<=2**(4*h): assert z**3<=64*2**h
        stats['reciprocal groups']+=1
assert Q(1,4)<Q(3,4)**3
assert Q(8,2**170)/(1-Q(3,4))==Q(1,2**165)<Q(3,10**12)
print(dict(stats))
