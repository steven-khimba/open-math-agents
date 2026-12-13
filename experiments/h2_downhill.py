"""Exact size-ordered cuts on the full successor graph including 2."""
from fractions import Fraction
from math import prod
from sympy import factorint


def check(n):
    X = {p:p**e for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values()) == 2*n
    edges = {(p,q):q**e for p,x in X.items() for q,e in factorint(x+1).items()}
    U = {p:prod(w for (r,q),w in edges.items() if r==p and X[q]>X[p]) for p in X}
    paths, bound = {}, {}
    for v in sorted(X,key=X.get):
        low = {p for p in X if X[p]<X[v]}
        high = set(X)-low
        tail = sum(Fraction(X[v]+1,X[p]+1) for p in high)
        outside = prod(w for (p,q),w in edges.items() if p in high-{v} and q in low)
        assert U[v] <= (1 if 2 in low else 2)*tail*outside
        reached = {q for p,q in edges if p in high-{v} and q in low}
        for i in sorted(low,key=X.get,reverse=True):
            if i in reached:
                reached.update(q for p,q in edges if p==i and X[q]<X[i])
        assert outside <= prod(U[i] for i in reached)*(2 if 2 in reached else 1)
        active = {i for i in reached if U[i]>1}
        if U[v]>1:
            paths[v] = 1+sum(paths[i] for i in active)
            bound[v] = 2*tail*prod(bound[i] for i in active)
            assert U[v] <= bound[v] <= (2*len(X))**paths[v]
        terminals = {p for p,q in edges if p in low and q in high}
        incoming = prod(w for (p,q),w in edges.items() if p in low and q in high)
        assert X[v]+1 <= 2*tail*incoming <= 2*tail*prod(U[i] for i in terminals)
        if v == 2:
            binary = 1+sum(paths[i] for i in terminals)
            assert X[2]+1 <= 2*tail*prod(bound[i] for i in terminals)
            assert X[2]+1 <= (2*len(X))**binary
    assert X[2] < 2*prod(U.values())
    assert sum(paths.values()) <= 2**len(paths)-1
    print(n, 'rows',len(X),'active',len(paths),'paths',sum(paths.values()),'binary',binary)


for n in (6,60,90,87360,146361946186458562560000):
    check(n)
