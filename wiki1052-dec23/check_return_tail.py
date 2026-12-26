"""Check the stronger local cut bound on every nonempty selection."""
from fractions import Fraction
from math import gcd,prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

count=0
for n in (6,60,90,87360,146361946186458562560000):
    X={p:p**e for p,e in factorint(n).items()}
    a=X[2].bit_length()-1
    nodes=sorted(set(X)-{2})
    edges={(p,q):gcd(X[p]+1,X[q]) for p in X for q in nodes}
    t={p:((X[p]+1)&-(X[p]+1)).bit_length()-1 for p in nodes}
    order=[2]
    path={2:set()}
    weight={2:1}
    for p in order:
        for q in nodes:
            if q not in path and edges[p,q]>1:
                path[q]=path[p]|{q}
                weight[q]=weight[p]*(X[q]//edges[p,q])
                order.append(q)
    for mask in range(1,1<<len(nodes)):
        K=[p for j,p in enumerate(nodes) if mask>>j&1]
        A=set.union(*(path[p] for p in K))
        T=sum(t[p] for p in A)
        B=prod(edges[p,q] for p in nodes if p not in A for q in A)
        D=prod(edges[p,q] for p in A|{2} for q in nodes if q not in A)
        M=max(weight[p] for p in K)
        v=min(t[p] for p in K)
        assert B*(2**a+1)*prod(Fraction(X[p]+1,X[p]) for p in A)==D<<T
        gap=(D<<T)-(B<<a)
        assert gap>=1<<min(a,T)
        assert gap<<v <= (14*len(K)*B*M)<<a
        count+=1
print(count,'nonempty selections, five examples')
