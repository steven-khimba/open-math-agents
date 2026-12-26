"""Check the finite implications in Entropy5, without assuming any D."""
from math import log2, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")
for n in (6, 60, 90, 87360, 146361946186458562560000):
    X = {int(p): int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values()) == 2*n
    P = {(u,int(v)):int(v**e) for u,x in X.items() for v,e in factorint(x+1).items()}
    Y = {v:x*(2 if v==2 else 1) for v,x in X.items()}
    assert all(prod(p for (i,j),p in P.items() if j==v)==y for v,y in Y.items())
    N = log2(n)
    w = {edge:log2(p) for edge,p in P.items()}
    E = sum(t*log2(log2(Y[v])/t) for (u,v),t in w.items())
    O = sum(t*log2(log2(X[u]+1)/t) for (u,v),t in w.items())
    err = 2*(log2(N+1)+2)
    assert abs(E-O)<=err
    tested = eligible = nonzero = 0
    for d in (2,3,8):
        good = {(u,v) for u,v in P if X[v]**d >= X[u]}
        big = {(u,v) for (u,v),p in P.items() if p**d >= Y[v]}
        F = sum(t for e,t in w.items() if e not in good)
        for mask in range(1,1<<len(X)):
            S = {v for i,v in enumerate(X) if mask>>i & 1}
            H = sum(log2(X[v]) for v in S)
            G = sum(t for (u,v),t in w.items() if v in S and (u,v) not in big)
            reach = S
            failed = False
            for L in range(1,6):
                tested += 1
                failed |= any(u in reach and v in S for u,v in good & big)
                reach = {v for u,v in good if u in reach}
                if failed:
                    continue
                eligible += 1
                R = 1+(N+2)/(L+1)
                nonzero += H>R+1e-10
                assert H <= F+G+R+1e-10
                assert 2*E >= log2(d/2)*(H-R)-err-1e-10
                for k in (1,2,3):
                    top = sum(sum(sorted((t for (i,j),t in w.items() if j==v),
                                         reverse=True)[:k]) for v in S)
                    assert top <= F+k*(N+1)/d+R+1e-10
    print(n, "tested", tested, "eligible", eligible, "positive H-R", nonzero)
