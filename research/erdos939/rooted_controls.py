"""Enumerate placements using products of ordinary residues, without the tree or binary matrix."""
from rooted import cases
from itertools import product,combinations
from math import prod
from functools import lru_cache
@lru_cache(None)
def residues(p,d):
    return {pow(x,d,p) for x in range(1,p)}
def subsets(L):
    for i in range(len(L)+1):yield from combinations(L,i)
def run(a,P,R,H,odd):
    O=[a]+P+R
    S=O+H
    assert all(len(residues(p,4))==(p-1)//4 and p-1 in residues(p,4) for p in P)
    live=[]
    for g in product(range(3),repeat=len(S)):
        loc=dict(zip(S,g))
        if prod(q for q in O if loc[q])%8 not in (1,7):continue
        for p in P:
            T=[q for q in O if loc[q]!=loc[p]]
            if loc[p] and odd:T.append(2)
            if prod(T)%p not in residues(p,2):break
            if any(q%p not in residues(p,2) for q in T):continue
            u=prod(T)*prod(q*q for q in H if loc[q]!=loc[p])
            if u%p not in residues(p,4):break
        else:live.append(g)
    assert live==[(0,)*len(S)]
    inside=[]
    for W in subsets([q for q in S if q%4==1]):
        D=prod(q for q in O if q not in W)*(2 if odd else 1)
        if all(D%q in residues(q,2) for q in W) and all(prod(p for p in W if p in O)%q in residues(q,2) for q in O if q not in W):
            inside.append(W)
    assert inside==[()]
    split=[]
    for m in subsets(O):
        if any(2 not in residues(q,2) for q in m):continue
        for p in P:
            z=prod(q for q in O if (q in m)!=(p in m))
            if z%p not in residues(p,2):break
        else:split.append(m)
    assert split==[()]
    print('odd' if odd else 'even','placements',3**len(S),'W subsets',2**sum(q%4==1 for q in S),'m subsets',2**len(O),'only forced choices')
for i,c in enumerate(cases):
    run(*c,False)
    if i<3:run(*c,True)
