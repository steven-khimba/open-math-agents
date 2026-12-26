"""Recompute the automatic cut of Binary7 (8) by integer arithmetic."""
from math import gcd, prod
import networkx as nx
from sympy import factorint
if not __debug__:
    raise RuntimeError("Enable assertions")
cuts=cycles=0
for n in [6,60,90,87360,146361946186458562560000]:
    E={int(u):int(e) for u,e in factorint(n).items()}
    fac={u:{int(v):int(m) for v,m in factorint(u**e+1).items()} for u,e in E.items()}
    assert prod(u**e+1 for u,e in E.items())==2*n
    a=E[2]
    t={u:fac[u][2] for u in E if u!=2}
    prev=1
    for T in range(3,a+1):
        graph=nx.DiGraph()
        graph.add_node(2)
        for u in E:
            if u!=2 and t[u]>=T:
                continue
            for v in fac[u]:
                if v!=2:
                    graph.add_edge(u,v,cost=t[v])
        dist=nx.single_source_dijkstra_path_length(graph,2,weight='cost')
        H=min([a]+[d for v,d in dist.items() if v!=2 and t[v]>=T])
        V={v for v in dist if v!=2 and t[v]<T}
        assert set(fac[2])<=V
        g={v:gcd(E[v],*(fac[u].get(v,0) for u in V|{2})) for v in V}
        D=prod(E[v]//g[v] for v in V)
        assert D%prev==0
        prev=D
        # The automatic cut weights solve simultaneous rational equations.
        from sympy import Matrix, Rational
        order=sorted(V)
        M=Matrix([[Rational(fac[u].get(v,0),E[v]) for v in order] for u in order])
        W=(Matrix.eye(len(V))-M.T).inv()*Matrix([D*Rational(fac[2].get(v,0),E[v]) for v in order])
        assert all(1<=w<=D for w in W)
        den=1
        for w in W:
            den*=int(w.q)
        bound=(2*min(v**g[v] for v in fac[2]))**(D*den)
        bound*=prod((2**t[v]+1)**int(w*den) for v,w in zip(order,W))
        assert 2**(T*den)<=2**(H*den)<=bound
        cyclic=not nx.is_directed_acyclic_graph(graph.subgraph(V))
        cuts+=1
        cycles+=cyclic
        print(n,T,H,D,'cyclic' if cyclic else 'acyclic')
print(cuts,'cuts,',cycles,'cyclic')
