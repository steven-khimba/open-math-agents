"""Exact finite checks for LayerDensity.md, run from this directory."""
from ast import parse, literal_eval, Assign
from fractions import Fraction as Q
from math import prod
from pathlib import Path
from sympy import divisors, factorint, n_order, totient

known = literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                          if isinstance(x, Assign) and x.targets[0].id == 'known'))
counts = dict(splits=0, layers=0, moved=0, empty=0, above=0, below=0, groups=0, cuts=0, exact=0)
for a in range(1, 101):
    Y = 2**a+1
    fac = factorint(Y)
    for c in divisors(a):
        if c%2 == 0:
            continue
        counts['splits'] += 1
        b = a//c
        B = 2**b
        idx = {p:int(n_order(B,p))//2 for p in fac}
        assert all(c%i == 0 for i in idx.values())
        F = {}
        variation = 1
        for d in divisors(c):
            counts['layers'] += 1
            F[d], rem = divmod(B**d+1,prod(v for i,v in F.items() if d%i==0))
            assert rem == 0
            g = b*d//prod(factorint(d))
            N = b*int(totient(d))
            assert F[d] % (2**(g+1)) == 1+2**g
            L = Q(2**N,F[d])
            counts['above' if L>1 else 'below'] += 1
            if g>=4:
                assert abs(L-1) * 2**g < Q(3,2)
            S = {p for p in fac if idx[p]==d}
            P = prod(p**fac[p] for p in S)
            rat = Q(P,F[d])
            variation *= rat.numerator*rat.denominator
            counts['empty'] += int(not S)
            counts['moved'] += int(P!=F[d])
            for e in known:
                if e[2]!=a:
                    continue
                counts['groups'] += 1
                X = {p:p**k for p,k in e.items() if p!=2}
                t = {p:((x+1)&-(x+1)).bit_length()-1 for p,x in X.items()}
                h = {p:(x+1)>>t[p] for p,x in X.items()}
                child = {q:min(p for p in X if h[p]%q==0) for q in X if q not in fac}
                G = S | {q for q in child if child[q] in S}
                V = Q(prod(X[p] for p in S),P)
                R = prod(Q(h[p],prod(X[q] for q in child if child[q]==p))
                         if p in S else Q(h[p]) for p in G)/rat/V
                W = Q(2**N,2**sum(t[p] for p in G))/R
                assert W*prod(Q(X[p]+1,X[p]) for p in G)==L
                for p in sorted(G,key=X.get):
                    counts['cuts'] += 1
                    if W==1:
                        counts['exact'] += 1
                        O = {q for q in G if X[q]>=X[p]}
                        assert S<=O and P==F[d]
                        assert all(prod(q**k for q,k in factorint(h[r]).items() if q not in O)==1 for r in O)
                    W *= Q(X[p]+1,X[p])
        assert prod(F.values())==Y and c*c%variation==0
print(counts)
