"""Recompute the selected-input accounting without any asymptotic assumption."""
from sympy import factorint,n_order,divisors
from fractions import Fraction as F
from collections import Counter
from itertools import combinations,product
from math import prod
if not __debug__:raise RuntimeError('Assertions required')
stats=Counter()
for n in [6,60,90,87360,146361946186458562560000]:
    exp={int(q):int(e) for q,e in factorint(n).items()}
    X={q:q**e for q,e in exp.items()}
    edge={v:{int(q):int(q**e) for q,e in factorint(x+1).items()} for v,x in X.items()}
    assert prod(x+1 for x in X.values())==2*n
    odd=set(X)-{2}
    for size in range(len(odd)+1):
        for S in combinations(odd,size):
            origins={2,*S}
            H=sorted(odd-origins)
            choices=[[None]+[v for v in X if q in edge[v]] for q in H]
            for picks in product(*choices):
                parent=dict(zip(H,picks))
                Q=prod(X[q]//(edge[parent[q]][q] if parent[q] else 1) for q in H)
                assigned={}
                for q in H:
                    seen=set()
                    v=q
                    while v and v not in origins and v not in seen:
                        seen.add(v)
                        r=v
                        v=parent[v]
                    if v in origins:
                        d=int(n_order(v**(exp[v]&-exp[v]),r))//2
                        assigned[q]=(v,d)
                cost=extra=1
                for p in origins:
                    k=exp[p]&-exp[p]
                    u=exp[p]//k
                    for d in divisors(u):
                        group={q for q,w in assigned.items() if w==(p,d)}
                        def idx(q):
                            return 1 if q==2 else int(n_order(p**k,q))//2
                        initial={q:t for q,t in edge[p].items() if idx(q)==d}
                        A=prod((F(X[q]+1,X[q]) for q in group),start=F(1))
                        J=prod(X[q]//edge[parent[q]][q] for q in group)
                        U=V=1
                        for v in group|{p}:
                            for q,t in (initial if v==p else edge[v]).items():
                                if q in origins:U*=t
                                elif parent[q]!=v:V*=t
                                else:assert q in group
                        assert A*prod(initial.values())*J==U*V
                        cost*=V
                        extra*=J
                        for q in group:
                            if q in parent.values():continue
                            y=prod(t for w,t in edge[q].items() if w not in origins)
                            assert V%y==0
                            stats['terminals']+=1
                        stats['layers']+=1
                        stats['shared layers']+=J>1
                assert Q%cost==Q%extra==0
                stats['assignments']+=1
                stats['unreached']+=len(assigned)<len(H)
                stats['largest']+=all(parent[q] and edge[parent[q]][q]==max(edge[v].get(q,1) for v in X) for q in H)
print(dict(stats))
