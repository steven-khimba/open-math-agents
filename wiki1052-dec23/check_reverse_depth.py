"""All odd terminal subsets, using exact integers and fractions."""
from fractions import Fraction as F
from math import prod
from collections import Counter,deque
from sympy import factorint
if not __debug__:raise RuntimeError('Assertions required')
counts=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    e={int(q):int(k) for q,k in factorint(n).items()}
    Q={q:q**k for q,k in e.items()}
    assert prod(z+1 for z in Q.values())==2*n
    pay={v:{int(q):int(k) for q,k in factorint(z+1).items()} for v,z in Q.items()}
    odds=sorted(set(e)-{2})
    for mask in range(1,1<<len(odds)):
        target={q for i,q in enumerate(odds) if mask>>i&1}
        parent={q:None for q in target}
        todo=deque(target)
        while todo:
            child=todo.popleft()
            for s in odds:
                if child in pay[s] and s not in parent:
                    parent[s]=child
                    todo.append(s)
        U={2}|set(parent)
        R=sum(pay[v][2] for v in odds if v not in U)
        tail=sum(pay[v][2] for v in odds if v not in target)
        W=prod(F(Q[v]+1,Q[v]) for v in U)
        L=prod(r**k for v in U for r,k in pay[v].items() if r not in U)
        assert W*2**R==2*L and W>1
        assert F(1,2**R+1)<=1-1/W<=sum(F(1,Q[v]+1) for v in U)
        s=min(U,key=Q.get)
        c=(2**R+1)*len(U)
        assert Q[s]+1<=c and len(U)<=1+len(target)+tail
        if s!=2:
            gain=F(1)
            while parent[s] is not None:
                r=parent[s]
                m=pay[s][r]
                assert (Q[r]+1)**m <= (Q[s]+1)**e[r]
                gain*=F(e[r],m)
                counts['path edges']+=1
                s=r
            assert 2**(pay[s][2]*gain.denominator)<=c**gain.numerator
            if gain>1:counts['paths with gain']+=1
        else:assert 2**min(pay[v][2] for v in target)<=2**(tail+1)*(len(odds)+1)
        counts['subsets']+=1
    dist={2:0}
    todo=deque([2])
    while todo:
        v=todo.popleft()
        for r in pay[v]:
            if r not in dist:dist[r]=dist[v]+1;todo.append(r)
    assert set(dist)==set(e)
    for r in odds:
        for i in range(dist[r]):
            layer=[s for s in odds if dist[s]==i+1]
            upstream={s for s in odds if dist[s]>i+1}
            assert prod(Q[s] for s in layer)>=2**(sum(pay[s][2] for s in upstream|set(layer))-1)
            counts['distance layers']+=1
print(counts)
