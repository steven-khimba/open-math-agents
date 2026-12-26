"""Exact controls for frozen subtree and pure-list denominators."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from sympy import factorint

stats = Counter()

def check_forest(x, edge, p, parents):
    C = (x[p]+1)//prod(edge[p,q] for q in parents if parents[q]==p)
    I = {q:x[q]//edge[v,q] for q,v in parents.items()}
    for h in product(*(range(1+int(factorint(edge.get((q,p),1)).get(p,0))) for q in parents)):
        hv = dict(zip(parents,h))
        O = {q:(x[q]+1)//(p**hv[q]*prod(edge[q,v] for v in parents if parents[v]==q))
             for q in parents}
        i,o = prod(I.values()),prod(O.values())
        R = Q(x[p]*i,C*o*p**sum(h))
        assert prod(Q(x[q],x[q]+1) for q in parents)==R*Q(x[p]+1,x[p])
        stats['forests with return choices'] += 1
        for w in parents:
            sub = {w}
            for _ in parents:
                sub.update(q for q in parents if parents[q] in sub)
            Osub = prod(O[q] for q in sub)
            Idesc = prod(I[q] for q in sub if q!=w)
            s = sum(hv[q] for q in sub)
            D = prod(Q(x[q],x[q]+1) for q in sub)
            assert D == Q(x[w]*Idesc,Osub*p**s)
            target = o*R/D
            assert target == Q(x[p]*p**s*i*Osub,C*Idesc*x[w]*p**sum(h))
            stats['subtree identities'] += 1
            if x[w]>i*Osub:
                assert gcd(target.denominator,x[w])>1
                stats['surviving denominators'] += 1
            if p**s >= (4*C*i*o)**2:
                assert x[w]>i*o
                stats['large height'] += 1

for n in [6,60,90,87360,146361946186458562560000]:
    x = {int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(y+1 for y in x.values())==2*n
    edge = {(p,int(q)):int(q**e) for p,y in x.items() for q,e in factorint(y+1).items()}
    links = [(q,p) for p,q in edge if p!=2 and q!=2 and (x[p]+1)//edge[p,q] & ((x[p]+1)//edge[p,q]-1)==0 and edge[p,q]==x[q]]
    for keep in product([False,True],repeat=len(links)):
        nxt = {u:v for (u,v),ok in zip(links,keep) if ok}
        heads = set(x)-set(nxt.values())
        G = prod(x[q]+1 for q in heads)
        for q in nxt:
            assert gcd(x[q],G)==1
            stats['pure interior nodes'] += 1
    for p in x:
        todo,seen = [frozenset()],set()
        while todo:
            state = todo.pop()
            if state in seen:
                continue
            seen.add(state)
            parent = dict(state)
            if parent:
                check_forest(x,edge,p,parent)
            for u,v in edge:
                if (u==p or u in parent) and v not in parent and v not in (2,p):
                    todo.append(state|{(v,u)})
# Synthetic large powers test the sufficient condition even at small margins.
for p,w in [(2,3),(3,5),(5,7)]:
    for s in range(1,45):
        for i in range(1,10):
            for o in range(1,10):
                if p**s < (4*i*o)**2:
                    continue
                X = w
                while 2*X*i < p**s:
                    X *= w
                assert X > i*o and (i*o*p**(3*s))%X
                stats['synthetic size tests'] += 1
assert stats['surviving denominators'] and stats['pure interior nodes']
for k in sorted(stats):
    print(k,stats[k])
