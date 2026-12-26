"""Finite forest identities and capacity checks. No external abc evaluation."""
from collections import Counter
from itertools import product,combinations
from fractions import Fraction as F
from math import prod
from sympy import factorint
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()

def subsets(seq):
    for k in range(len(seq)+1):
        for part in combinations(seq,k): yield set(part)

def rad(x):
    return prod(factorint(x))

for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(y+1 for y in Q.values())==2*n
    pay={v:{int(q):int(q**e) for q,e in factorint(y+1).items()} for v,y in Q.items()}
    for S in subsets(set(Q)-{2}):
        rest=sorted(set(Q)-S-{2})
        for picks in product(*[[v for v in Q if w in pay[v]] for w in rest]):
            par=dict(zip(rest,picks))
            used=set()
            for s in S:
                V={s}
                while True:
                    new={w for w in rest if par[w] in V}-V
                    if not new:break
                    V.update(new)
                assert used.isdisjoint(V)
                used.update(V)
                amounts={v:prod(w for p,w in pay[v].items() if p in S or p==2) for v in V}
                extra=prod(Q[w]//pay[par[w]][w] for w in V-{s})
                outside=prod((Q[v]+1)//amounts[v] for v in V)//prod(pay[par[w]][w] for w in V-{s})
                assert Q[s]*extra<outside*prod(amounts.values())<2*Q[s]*extra
                counts['trees']+=1
                for marked in subsets(V):
                    if not marked:continue
                    kept=set(marked)
                    while True:
                        new={par[w] for w in kept-{s}}-kept
                        if not new:break
                        kept.update(new)
                    N=Q[s]*prod(Q[w]//pay[par[w]][w] for w in kept-{s})
                    L=prod(Q[w]+1 for w in kept)//prod(pay[par[w]][w] for w in kept-{s})
                    assert N<L<2*N
                    assert (L-N)*min(amounts[x] for x in marked)<=L*2*len(kept)*extra
                    assert rad(N*L)<=2*prod(S)*extra*outside*prod(amounts[x] for x in V-marked)
                    counts["pruned cuts"]+=1

# Small integer transfer matrices, allowing cycles and self-returns.
for data in product(range(3),repeat=6):
    f=list(data[:2])
    B=[data[2:4],data[4:]]
    H=[max(1,sum(B[i]),f[i]+sum(row[i] for row in B)) for i in range(2)]
    g=list(map(F,f))
    visits=[0,0]
    for depth in range(8):
        visits=[g[i]+visits[i] for i in range(2)]
        assert all(visits[i]<=H[i] for i in range(2))
        nxt=[sum(g[i]*B[i][j]/H[i] for i in range(2)) for j in range(2)]
        assert sum(nxt)<=sum(g)
        g=nxt
        counts["depth checks"]+=1
# A branch paid in part from a side input cannot spend that part twice.
for root,kept,side in product(range(1,8),repeat=3):
    if kept>root:continue
    for exit1 in range(kept+side+1):
        exit2=kept+side-exit1
        b1=min(kept,exit1)
        b2=min(kept-b1,exit2)
        assert b1+b2<=kept<=root and exit1+exit2-b1-b2<=side
        counts["root restrictions"]+=1
print(dict(counts))
