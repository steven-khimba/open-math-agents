"""Audit exact cancellation on successor neighbourhoods, without invoking abc."""
from fractions import Fraction
from math import prod
from sympy import Matrix, factorint


def audit(n):
    f = factorint(n)
    X = {p: p**e for p,e in f.items()}
    succ = {p: factorint(x+1) for p,x in X.items()}
    assert prod(x+1 for x in X.values()) == 2*n
    checks = 0
    nonunit = 0
    for p in X:
        def grow(S):
            return {r for b in S for r in succ[b] if r not in (2,p)}
        reached = {p}
        for depth in range(1,len(X)+1):
            old = reached.copy()
            reached |= grow(reached)
            for j in range(min(depth-1,len(reached)-1)+1):
                chosen = set(sorted(reached-{p}, reverse=True)[:j])
                active = {p}
                while True:
                    more = (grow(active) & chosen)-active
                    if not more:
                        break
                    active |= more
                assert grow(active) <= reached
                Q = sorted(active-{p})
                assert not (grow(active)-set(Q)) & chosen
                m = len(Q)
                M = Matrix(m,m,lambda i,j: (f[Q[i]] if i==j else 0)-succ[Q[i]].get(Q[j],0))
                L = int(M.det())
                assert 1 <= L <= prod(f[q] for q in Q)
                c = Matrix(1,m,lambda i,j: succ[p].get(Q[j],0))
                h = list(c*M.adjugate()) if m else []
                assert all(0 < v <= L for v in h)
                nonunit += L>1
                def strip(r):
                    return prod(b**v for b,v in succ[r].items() if b not in Q)
                A = X[p]**L
                B = strip(p)**L * prod(strip(q)**int(v) for q,v in zip(Q,h))
                ratio = Fraction(X[p]+1,X[p])**L
                for q,v in zip(Q,h):
                    ratio *= Fraction(X[q]+1,X[q])**int(v)
                assert Fraction(B,A) == ratio > 1
                assert set(factorint(A*B)) <= {2,p}|(reached-chosen)
                checks += 1
            if old == reached:
                break
    return checks, nonunit


if __name__ == '__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        print(n,audit(n))
