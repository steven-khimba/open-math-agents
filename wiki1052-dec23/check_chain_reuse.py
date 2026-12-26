"""Exact chain identities and controlled examples of repeated filling."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import prod
from sympy import factorint

stats=Counter()

def valuation(x,p):
    h=0
    while x%p==0:
        h+=1
        x//=p
    return h

def check(X, chains, p):
    assert sorted(sum(chains,[]))==sorted(X)
    data=[]
    for path in chains:
        v0=X[path[0]]
        s=0
        coef=Q(1)
        terms=[]
        for i,j in zip(path,path[1:]):
            t=valuation(X[j]+1,p)
            ratio=Q(X[j]+1,p**t*X[i])
            s+=t
            coef/=ratio
            terms.append((s,coef))
            assert Q(X[j]*coef,p**s)==v0-sum(c/p**s1 for s1,c in terms)
            stats['links']+=1
            stats['nonunit ratios']+=ratio!=1
        norm=(v0-sum(c/p**h for h,c in terms))/Q(v0+1)
        assert norm==prod(Q(X[v],X[v]+1) for v in path)
        data.append((v0,terms))
    stats['covers']+=1
    # Cut at every pair of integer powers of the base up to the maximum scale.
    top=max([s for _,row in data for s,_ in row]+[0])
    max0=max(x for x,_ in data)
    while p**(top+1)<=max0:
        top+=1
    for lo,hi in combinations(range(1,top+1),2):
        if any(p**lo<=x<p**hi for x,_ in data):
            continue
        rows=[]
        for x,row in data:
            if x>=p**hi: continue
            c=(x-sum(y/p**s for s,y in row if s<lo))/Q(x+1)
            assert c>0
            rows.append([(0,c)]+[(s,-y/Q(x+1)) for s,y in row if lo<=s<hi])
        assert prod(row[0][1] for row in rows)>Q(1,2)
        stats['cutoffs with >=2 active chains']+=sum(len(row)>1 for row in rows)>=2
        normalized=Q(0)
        for choice in product(*rows):
            deg=sum(s for s,_ in choice)
            val=prod(y for _,y in choice)
            if not deg: val-=Q(1,2)
            assert val*(-1)**sum(s>0 for s,_ in choice)>0
            normalized+=val/p**deg
            stats['signed choices']+=1
        assert normalized==prod(sum(y/p**s for s,y in row) for row in rows)-Q(1,2)>0
        stats['cutoffs']+=1

for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    # Every subcollection of exact binary links.
    links=[(u,v) for u in X if u!=2 for v in X if v!=2 and (X[v]+1)>>valuation(X[v]+1,2)==X[u]]
    for keep in product([False,True],repeat=len(links)):
        onward=dict(edge for edge,k in zip(links,keep) if k)
        chains=[]
        for q in set(X)-set(onward.values()):
            path=[q]
            while path[-1] in onward:
                path.append(onward[path[-1]])
            chains.append(path)
        check(X,chains,2)
    # Allow short generalised links with both denominator and numerator errors.
    for p in (2,3,5):
        for i,j in permutations(X,2):
            check(X,[[i,j]]+[[v] for v in X if v not in (i,j)],p)

print('actual examples',dict(stats))
stats.clear()
# Synthetic products. Replacing x by x+1 and x(x+2) preserves the
# reciprocal product and squares the latter successor. No primality claim.
for depth in range(2,7):
    X={}
    paths=[]
    for base in (3,5,7,13,64):
        v=base
        path=[]
        for _ in range(depth):
            path.append(len(X))
            X[path[-1]]=v+1
            v=v*(v+2)
        path.append(len(X))
        X[path[-1]]=v
        paths.append(path)
    assert prod(Q(x,x+1) for x in X.values())==Q(1,2)
    check(X,paths,2)
print('synthetic products',dict(stats))
stats.clear()

# At the formal level (1-x)(1-x-...-x^r) = 1-2x+x^(r+1).
# Reuse x from the first chain repeatedly, until the terminal exponent.
for r in range(3,201):
    c=Counter()
    for i,j in product(range(2),range(r+1)):
        c[i+j]+=(-1)**((i>0)+(j>0))
    assert {d:v for d,v in c.items() if v}=={0:1,1:-2,r+1:1}
    term=(0,0)
    while True:
        full=tuple(x or 1 for x in term)
        target=sum(full)
        if target==r+1:break
        assert c[target]==0 and 1<=target<=r and target>sum(term)
        term=(0,target)
        stats['exact reuse transitions']+=1
    assert target==r+1
print(dict(stats))
