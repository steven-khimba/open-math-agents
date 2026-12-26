"""Exact controls for the joint scale count and cancellation."""
import ast
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
from random import Random

stats=Counter()
rng=Random(1052)
for _ in range(250):
    n=rng.randrange(1,35)
    parent=[rng.randrange(-1,i) for i in range(n)]
    # z=2^h. Integral h makes all the double-scale charges dyadic.
    h=[rng.randrange(0,100) for _ in parent]
    sub=[{i} for i in range(n)]
    for i in reversed(range(n)):
        if parent[i]>=0:
            sub[parent[i]].update(sub[i])
    for i in range(n):
        total=0
        # Put all costs over denominator 2^104.
        for j in range(h[i]+1,105):
            x=1<<(104+h[i]-j)
            charge=0
            singles=0
            for k in range(9):
                w=[(4+b)<<(104-k) for r in sub[i] if (b:=max(0,j-h[r]))<=2**k]
                charge+=min(x,sum(w))
                singles+=sum(min(x,u) for u in w)
            assert charge<=singles<=len(sub[i])*x*(5+j-h[i])
            total+=charge
            stats['scale rows']+=1
        assert total<=min(9,12*len(sub[i]))*(1<<104)
        stats['origins']+=1
    stats['forests']+=1
known=next(ast.literal_eval(t.value) for t in ast.parse(Path(__file__).with_name('check_height.py').read_text()).body if isinstance(t,ast.Assign) and t.targets[0].id=='known')
for e in known:
    X={p:p**i for p,i in e.items()}
    odds=sorted(set(e)-{2})
    S={p for p in odds if (X[2]+1)%p==0}
    parent={q:next((p for p in S if (X[p]+1)%q==0),None) for q in set(odds)-S}
    child={p:[q for q in parent if parent[q]==p] for p in odds}
    for mask in range(1<<len(odds)):
        seeds={p for j,p in enumerate(odds) if mask>>j&1}
        rows=seeds|{q for p in seeds for q in child[p]}
        roots={p for p in rows if parent.get(p) not in rows}
        a={p:F(X[p]+1,prod(X[q] for q in child[p])) for p in rows}
        assert prod(a.values(),start=F(1))/prod(X[p] for p in roots)==prod(F(X[p]+1,X[p]) for p in rows)
        stats['closures']+=1
        stats['enlarged']+=int(seeds!=rows)
print(dict(stats))
