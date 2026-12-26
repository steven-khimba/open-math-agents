"""Finite checks for the layer and routing identities. No asymptotic tests."""
from math import log2, prod
from sympy import factorint
if not __debug__: raise RuntimeError("Enable assertions")

for n in [6,60,90,87360,146361946186458562560000]:
    X = {int(p):int(p**e) for p,e in factorint(n).items()}
    fac = {p:factorint(t+1) for p,t in X.items()}
    odd = sorted(set(X)-{2})
    seed = set(fac[2])
    t = {p:fac[p][2] for p in odd}
    layers = 0
    for z in odd:
        U = {z}
        while not U & seed:
            D = {v for v in odd if U.intersection(fac[v])} - U
            assert D and prod(X[v] for v in D) >= 2**sum(t[v] for v in U)
            U |= D
            layers += 1
    H = {p:log2(X[p]) for p in odd}
    L = {p:fac[2].get(p,0)*log2(p) for p in odd}
    Q = {(p,q):fac[p].get(q,0)*log2(q)/log2(X[p]+1) for p in odd for q in odd}
    def move(w):
        return {q:sum(w[p]*Q[p,q] for p in odd) for q in odd}
    HQ = move(H)
    assert all(HQ[p]+L[p]<=H[p]+1e-10 for p in odd)
    checks=0
    for start in [None]+odd:
        mass = L if start is None else {p:int(p==start) for p in odd}
        stopped = dict.fromkeys(odd,0)
        for j in range(1,65):
            for z in odd:
                stopped[z]+=mass[z]*t[z]/log2(X[z]+1)
                cap = t[z] if start is None else j*t[z]/H[start]
                assert stopped[z] <= cap+1e-10
                checks+=1
            mass=move(mass)
            if start is None: assert sum(mass.values())<=sum(H.values())/j+1e-10
    print(n,layers,checks)
