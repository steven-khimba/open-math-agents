"""Finite cut checks. No asymptotic constants are estimated here."""
from itertools import combinations
from math import gcd, prod
import networkx as nx
from sympy import factorint
if not __debug__:
    raise RuntimeError("Enable assertions")
cuts=packets=groups=over=0
for n in (6,60,90,87360,146361946186458562560000):
    E={int(p):int(e) for p,e in factorint(n).items()}
    X={p:p**e for p,e in E.items()}
    F={p:{int(q):int(m) for q,m in factorint(x+1).items()} for p,x in X.items()}
    assert prod(x+1 for x in X.values())==2*n
    for j in range(1,len(E)+1):
        for S in combinations(E,j):
            if all(E[u]==1 for u in S):
                continue
            groups+=1
            if 2 in S and sum(F[u].get(2,0) for u in S)>E[2]:
                over+=1
            outside={q for p in S for q in F[p] if q not in S}
            assert outside=={q for q in set(E)-set(S) if any((X[p]+1)%q==0 for p in S)}
            if len(S)<len(E):
                assert outside
    if E[2]>=2:
        assert max(X.values())<=1+max(X[p] for p in E if E[p]>=2)
    a=E[2]
    t={p:F[p][2] for p in E if p!=2}
    prev=1
    for T in range(3,a+1):
        G=nx.DiGraph()
        for u in E:
            if u==2 or t[u]<T:
                for v in F[u]:
                    if v!=2:
                        G.add_edge(u,v,cost=t[v])
        dist=nx.single_source_dijkstra_path_length(G,2,weight='cost')
        H=min([a]+[d for v,d in dist.items() if v!=2 and t[v]>=T])
        V=sorted(v for v in dist if v!=2 and t[v]<T)
        rows=[tuple(F[u].get(v,0)%E[v] for v in V) for u in [2]+V]
        subgroup={tuple(0 for v in V)}
        queue=list(subgroup)
        while queue:
            x=queue.pop()
            for row in rows:
                y=tuple((b+c)%E[v] for v,b,c in zip(V,x,row))
                if y not in subgroup:
                    subgroup.add(y)
                    queue.append(y)
        delta=len(subgroup)
        assert delta%prev==0
        prev=delta
        C=sum(c for c in t.values() if c<T)
        for p in F[2]:
            i=V.index(p)
            g=gcd(E[p],*(row[i] for row in rows))
            r=E[p]//g
            assert len({y[i] for y in subgroup})==r
            assert T<=H and 2**H<=(2*p**g*3**C)**(delta*r)
            packets+=1
        cuts+=1
print(groups,'subsets containing a repeated row,',over,'exceed the naive binary budget')
print(cuts,'automatic cuts,',packets,'seed checks for Binary8 (4)')
