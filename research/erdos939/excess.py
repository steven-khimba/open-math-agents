"""Enumerate the possible signed coefficient triples under a bound on abc/R^4."""
from math import prod
from itertools import product
from functools import lru_cache
import twists as T
import sys
def primepowers(n):
    p=2
    while p*p<=n:
        v=0
        while n%p==0:n//=p;v+=1
        if v:yield p,v
        p+=1
    if n>1:yield n,1
def patterns(B):
    for D in range(1,B+1):
        ps=list(primepowers(D))
        if any(e>=4 for p,e in ps):continue
        odd=[(p,e) for p,e in ps if p!=2]
        if all(p<=11 for p,e in odd):continue
        T.primes=[p for p,e in odd]
        for where in product(range(3),repeat=len(odd)):
            a,b,c=(prod(p**e for j,(p,e) in zip(where,odd) if j==i) for i in range(3))
            a*=D//(a*b*c)
            for i,j in [(-1,-1),(-1,1),(1,-1)]:
                t=(a,i*b,j*c)
                if i*b>j*c or not T.viable(t): continue
                yield D,t
if __name__=='__main__':
    B=int(sys.argv[1])
    T.rank={}
    rows=list(patterns(B))
    print('local',len(rows),'odd fourths',sum(t[1:]==(-1,1) for _,t in rows),flush=True)
    for i in range(3):
        work=[]
        for D,t in rows:
            T.primes=[p for p,e in primepowers(D) if p!=2]
            work.append((D,t,T.curves(t)[i]))
        for j in range(0,len(work),100):
            T.rank_bounds(d for _,_,d in work[j:j+100])
        rows=[(D,t) for D,t,d in work if T.rank[d]]
        print('after rank',i,len(rows),flush=True)
    for D,t in rows:print(D,t)
