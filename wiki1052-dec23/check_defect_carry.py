"""Enumerate every whole-power forest in the five examples, retaining all monomials."""
from math import prod, factorial
from collections import Counter
from sympy import factorint

def v2(x):
    return (x & -x).bit_length()-1

def check(n):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(y+1 for y in X.values())==2*n
    a=v2(n)
    possible={v:{q for q,w in X.items() if q!=2 and (x+1)%w==0} for v,x in X.items()}
    todo={frozenset()}
    seen=set()
    counts=Counter()
    while todo:
        edges=todo.pop()
        if edges in seen: continue
        seen.add(edges)
        par=dict(edges)
        reached={2}|set(par)
        todo.update(edges|{(q,p)} for p in reached for q in possible[p] if q not in reached)
        child={p:{q for q in par if par[q]==p} for p in reached}
        E={p:(X[p]+1)//(prod(X[q] for q in child[p])*(1 if p==2 else 2)) for p in reached}
        delta=a+1-len(par)
        P=prod(E.values())
        assert 1<P<=2**delta
        marked={p for p in par if E[p]>1}
        leaves={p for p in par if not child[p]}
        L=len(leaves)
        assert factorial(L+1)<=P
        def expansion(v):
            # Keep each antichain separately, including those with equal degrees.
            small={frozenset():(0,1)}
            for q in child[v]:
                sub=expansion(q)
                small={A|B:(i+j,c*d) for A,(i,c) in small.items() for B,(j,d) in sub.items()}
            out={frozenset():(0,1)}
            if E[v]>1: out[frozenset({v})]=(int(v!=2),E[v]-1)
            out.update({A:(i+int(v!=2),c*E[v]) for A,(i,c) in small.items() if A})
            assert sum(c<<i for i,c in out.values())==X[v]+int(v==2)
            return out
        terms=expansion(2)
        del terms[frozenset()]
        d=min(i for i,c in terms.values())
        assert d<=3
        assert sum(c for i,c in terms.values())==P-1
        assert sum(c<<i for i,c in terms.values())==2**a
        K=sum(c.bit_count() for i,c in terms.values())
        assert a<=d+P-2 and a<=d+(delta-1)*len({i for i,c in terms.values()})
        assert a<=d+delta-1+K-1
        assert K<=delta*len(terms)
        if L:
            assert len(terms)*L**L <= (L+len(marked))**L
        else: assert len(terms)==1
        counts['forests']+=1
        counts['depth '+str(d)]+=1
        counts['containing a repeated base']+=any(X[q]>q for q in par)
        counts['branching below 2']+=any(len(child[q])>=2 for q in par)
    print(n,dict(counts))
for n in (6,60,90,87360,146361946186458562560000):
    check(n)
