"""Small exact checks for the two forest conventions in LargeFork.md."""
from collections import Counter
from math import prod
from sympy import factorint, isprime

stats=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    paid={p:{int(q):int(q**e) for q,e in factorint(x+1).items() if q!=2}
          for p,x in X.items()}
    for mode in ('split','repeated'):
        stops={q for q in X if q!=2 and (sum(q in r for r in paid.values())>1
                 if mode=='split' else X[q]!=q)}
        parent={}
        def explore(p):
            for q,v in paid[p].items():
                if q not in stops:
                    assert q not in parent and X[q]==v
                    assert p==2 or X[p]>=2*X[q]-1
                    parent[q]=p
                    explore(q)
        explore(2)
        D=prod(v for p in set(parent)|{2} for q,v in paid[p].items() if q in stops)
        for Z in sorted({3}|{X[q] for q in parent}):
            high={q for q in parent if X[q]>Z}
            boundary={q for q,p in parent.items() if q not in high and p in high|{2}}
            assert all(parent[q] in high|{2} for q in high)
            leaves=set()
            for q in boundary:
                while q in parent.values():
                    q=next(w for w in parent if parent[w]==q)
                assert q not in leaves
                leaves.add(q)
                if not paid[q]:
                    assert X[q]==q and (q+1)&q==0
                else:
                    assert set(paid[q])<=stops
            M=sum(isprime(2**j-1) for j in range(2,(Z+1).bit_length()))
            assert len(boundary)<=M+sum(factorint(D).values())
            T=prod(v for p in high|{2} for q,v in paid[p].items() if q not in high)
            assert D*prod(X[q] for q in boundary)%T==0
            assert T*prod(X[q] for q in high)==prod(prod(paid[p].values()) for p in high|{2})
            stats[mode+' cuts']+=1
            stats['empty']+=not high
            stats['one path']+=bool(high) and len({parent[q] for q in high})==len(high)
            stats['incomparable']+=len({parent[q] for q in high})<len(high)
            stats['boundary vertices']+=len(boundary)
print(dict(stats))
