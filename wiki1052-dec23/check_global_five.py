"""Finite forest identities. No estimate of the existential exponent cutoff."""
from sympy import factorint
from math import prod
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Assertions required')
counts=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(z+1 for z in Q.values())==2*n
    pay={v:{int(q):int(q**e) for q,e in factorint(z+1).items()} for v,z in Q.items()}
    incoming={q:[s for s in Q if q in pay[s]] for q in Q}
    required={2}|{q for q in Q if len(incoming[q])!=1}
    optional=set(Q)-required
    for i in range(len(optional)+1):
        for extra in combinations(optional,i):
            roots=required|set(extra)
            tree={}
            for q in Q:
                r=q
                while r not in roots:
                    s,=incoming[r]
                    assert pay[s][r]==Q[r] and (Q[r]<Q[s] or s==2)
                    r=s
                tree[q]=r
            counts['forests']+=1
            for r in roots:
                vertices={v for v in Q if tree[v]==r}
                exits=prod(w for v in vertices for t,w in pay[v].items() if t in roots)
                assert F(exits,Q[r])==prod(F(Q[v]+1,Q[v]) for v in vertices)
                assert Q[r]<exits<=2*Q[r]
                weights=sorted((pay[s][r] for s in incoming[r]),reverse=True)
                assert prod(weights)==Q[r]*(2 if r==2 else 1)
                counts['roots']+=1
                counts['nonempty tails']+=int(len(weights)>5)
            for k in [1,2,3,5,10]:
                for r in roots:
                    weights=sorted((pay[s][r] for s in incoming[r]),reverse=True)
                    omitted=prod(w for w in weights[:5] if w<r**k)
                    assert omitted<=r**(5*(k-1))
                    counts['trims']+=1
print(counts)
