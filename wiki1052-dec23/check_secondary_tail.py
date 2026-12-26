"""Finite graph controls and exact segment identities (no abc test)."""
from itertools import product
from collections import Counter
from math import prod
from sympy import factorint
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()

def subsets(V):
    for bits in product([0,1],repeat=len(V)):
        yield {v for v,b in zip(V,bits) if b}

def segments(R,K,parent,small):
    C=set(K)
    while True:
        add={parent[x] for x in C if parent[x] in R}-C
        if not add: break
        C.update(add)
    assert all(parent[x] not in R-C for x in C)
    edges={q:[x for x in C if parent[x]==q]+([None] if q in K else []) for q in C}
    roots=sum(parent[q] not in C for q in C)
    forks={q for q in C if len(edges[q])>1}
    assert len(forks)+roots<=len(K)
    T=set()
    used=set()
    pieces=[]
    for q in C&small:
        path=[q]
        while path[-1] not in forks:
            x,=edges[path[-1]]
            assert x not in path
            path.append(x)
            if x is None or x in small: break
        if path[-1] in forks and (path[-1] not in small or len(path)==1):
            T.add(q)
            continue
        assert path[-1] is None or path[-1] in small
        assert not used.intersection(path[:-1])
        used.update(path[:-1])
        assert all(w not in K and w not in forks for w in path[:-2])
        assert path[-2] not in K or path[-1] is None
        pieces.append(path)
    assert len(T)<=len(forks)
    assert {p[0] for p in pieces}==(C&small)-T
    counts['configurations']+=1
    if K and not roots: counts['all components cyclic']+=1
    if T:counts['exceptions']+=1
    return pieces

V=set(range(4))
for choices in product(*[[None]+sorted(V-{v}) for v in V]):
    parent=dict(zip(V,choices))
    for K in subsets(V):
        for small in subsets(V):segments(V,K,parent,small)
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(y+1 for y in Q.values())==2*n
    pay={v:{int(q):int(q**e) for q,e in factorint(y+1).items()} for v,y in Q.items()}
    R=set(Q)-{2}
    for v in R:
        # Enumerate simple directed segments, including the final binary edge.
        def visit(p):
            x=p[-1]
            for r,f in pay[x].items():
                if r in p:continue
                V,I,E=(Q[x]+1)//f,1,1
                for a,b in reversed(list(zip(p,p[1:]))):
                    i=Q[b]//pay[a][b]
                    o=(Q[a]+1)//pay[a][b]
                    I,E,V=i*I,i*I+o*E,o*V
                assert I*Q[p[0]]+E==V*f and 1<=E<=2*I*V
                counts['integer segments']+=1
                if r==2:counts['formal leaves']+=1
                else:visit(p+[r])
        visit([v])
print(dict(counts))
