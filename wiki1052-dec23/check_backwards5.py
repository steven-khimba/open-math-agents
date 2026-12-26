"""Finite stopped walks with actual repeat costs, without abc."""
from math import log2, prod
from sympy import factorint
import networkx as nx
if not __debug__:
    raise RuntimeError("Enable assertions")
tol=1e-8
for n in (6,60,90,87360,146361946186458562560000):
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    w={(u,int(v)):int(e)*log2(v) for u,x in X.items()
       for v,e in factorint(x+1).items() if v!=2}
    F=w.copy()
    G=nx.DiGraph(list(F))
    removed=total=0
    while not nx.is_directed_acyclic_graph(G):
        cycle=nx.find_cycle(G)
        delta=min(F[e] for e in cycle)
        for e in cycle:
            F[e]-=delta
            if not F[e]:
                G.remove_edge(*e)
        removed+=1
    J={v:sum(f for (u,t),f in F.items() if t==v) for v in X}
    cost=sum(log2(v) for v in X if v!=2)+sum(f-log2(v) for (u,v),f in w.items())
    for z in X:
        if z==2:
            continue
        leak=J[z]-sum(f for (u,v),f in F.items() if u==z)
        assert leak>0 and abs(leak-log2(X[z])+sum(f for (u,v),f in w.items() if u==z))<tol
        rows=[]
        for path in nx.all_simple_paths(G,2,z):
            ps=[F[u,v]/J[v] for u,v in zip(path,path[1:])]
            rows.append((tuple(path[::-1]),ps[::-1],prod(ps)))
        total+=len(rows)
        assert abs(sum(m for _,_,m in rows)-1)<tol
        for v in X:
            assert leak*sum(m for seq,_,m in rows if v in seq[:-1])<=J[v]+tol
        assert leak*sum(m*sum(ps) for _,ps,m in rows)<=cost+tol
        length=sum(m*len(ps) for _,ps,m in rows)
        full=-sum(m*log2(m) for _,_,m in rows)
        assert length*log2(length*leak/cost)<=full+tol and full<=log2(len(rows))+tol
        for L in range(1,min(len(seq) for seq,_,_ in rows)):
            W=len({seq[:L+1] for seq,_,_ in rows})
            entropy=sum(m*sum(-log2(p) for p in ps[:L]) for _,ps,m in rows)
            assert L*log2(leak*L/cost)<=entropy+tol and entropy<=log2(W)+tol
    print(n,"cycles removed",removed,"stopped paths",total)
