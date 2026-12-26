"""Check integral tree expansions and derivative extraction on five examples."""
from itertools import product, combinations
from math import prod
from sympy import factorint, Poly, symbols, n_order, ZZ

x = symbols("x")
if not __debug__: raise RuntimeError("Enable assertions")
for n in [6,60,90,87360,146361946186458562560000]:
    X = {int(p):int(p**e) for p,e in factorint(n).items()}
    fac = {p:factorint(t+1) for p,t in X.items()}
    incoming = {q:{p:q**f[q] for p,f in fac.items() if q in f}
                for q in X if q!=2}
    assert all(prod(src.values())==X[q] for q,src in incoming.items())
    trials = 0
    for p in fac[2]:
        d = int(n_order(2,p))//2
        # Each set is connected down the chosen edges, with no cycle.
        reachable = {p}
        for _ in X:
            reachable |= {q for v in reachable for q in fac[v] if q!=2}
        others = sorted(reachable-{p})
        for picks in product(*[[None]+list(incoming[q].keys() & reachable) for q in others]):
            parent = {q:v for q,v in zip(others,picks) if v is not None}
            V = {p}|parent.keys()
            seen = {p}
            for _ in V:
                seen |= {q for q,v in parent.items() if v in seen}
            if V!=seen: continue
            children = {v:[q for q in parent if parent[q]==v] for v in V}
            I = {q:X[q]//incoming[q][v] for q,v in parent.items()}
            W = prod(I.values())
            t = {q:fac[q][2] for q in V}
            O = {v:(X[v]+1)//(2**t[v]*prod(incoming[q][v] for q in children[v])) for v in V}
            for k in range(1,min(3,len(V))+1):
                for marks in combinations(sorted(V),k):
                    for delta in (1,2,3):
                        M = {v:(2*delta*t[v]+d)//(2*d) if v in marks else 0 for v in V}
                        def tree(v):
                            return 2**t[v]*O[v]*x**M[v]*prod(tree(q)/I[q] for q in children[v])-1
                        G = Poly(W*tree(p),x,domain=ZZ)
                        assert G.eval(1)==W*X[p] and G.degree()==sum(M.values())
                        assert len(G.terms())<=2**k
                        U = Poly(1+2**d*x**delta,x,domain=ZZ)
                        R = next(f for f,e in U.factor_list()[1] if f.eval(1)%p==0)
                        Q,T,j = G,G,0
                        while Q.rem(R).is_zero:
                            Q=Q.exquo(R)
                            T=Poly(x*T.diff().as_expr(),x,domain=ZZ)
                            j+=1
                        assert j<len(G.terms()) and not T.rem(R).is_zero
                        if Q.eval(1)%p==0:
                            assert T.eval(1)%p==0 and R.resultant(T)%p==0
                        if G.degree()>0:
                            assert Q.degree()>0
                        trials+=1
    print(n,trials,flush=True)
