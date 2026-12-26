"""Check actual internal matrices, outside products and abundance cuts."""
from collections import Counter
from math import prod
from sympy import Matrix, factorint
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
counts=Counter()
for n in [6,60,90,87360,146361946186458562560000]:
    e={int(v):int(m) for v,m in factorint(n).items()}
    X={v:v**m for v,m in e.items()}
    pay={v:{int(w):int(m) for w,m in factorint(x+1).items()} for v,x in X.items()}
    assert prod(x+1 for x in X.values())==2*n
    odd=sorted(set(e)-{2})
    for mask in range(1,1<<len(odd)):
        B=[v for i,v in enumerate(odd) if mask>>i&1]
        A=Matrix([[e[w]*(w==v)-pay[v].get(w,0) for w in B] for v in B])
        assert A.det()>0
        deficits=[sum(A[:,i]) for i in range(len(B))]
        assert min(deficits)>=0 and max(deficits)>0
        assert deficits==[sum(pay[u].get(w,0) for u in X if u not in B) for w in B]
        internal=prod(w**m for v in B for w,m in pay[v].items() if w in B)
        outside=prod(w**m for v in B for w,m in pay[v].items() if w not in B)
        shifts=prod(X[v]+1 for v in B)
        bases=prod(X[v] for v in B)
        assert bases<shifts<2*bases and internal*outside==shifts
        assert internal*prod(w**m for w,m in zip(B,deficits))==bases
        counts['subsets']+=1
        counts['columns']+=len(B)
        counts['with fully supplied column']+=min(deficits)==0
        counts['with shared supplier']+=any(len(set(pay[u])&set(B))>1 for u in X)
    counts['examples']+=1
print(dict(counts))
