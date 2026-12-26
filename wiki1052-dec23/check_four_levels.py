"""Balanced abstract flows, not candidate integers. Units R=1."""
from math import log2, isclose
import networkx as nx

def build(m,M):
    levels=[[(i,j) for j in range(M*2**(m-i))] for i in range(m+1)]
    graph=nx.DiGraph()
    for i,level in enumerate(levels):
        for j,s in enumerate(level):
            graph.add_edge(s,level[(j+1)%len(level)])
            if i in (0,m):
                graph.add_edge(s,level[j-1])
            if i<m:
                graph.add_edge(s,levels[i+1][j//2])
        if i<m:
            senders=[v for upper in levels[i+1:] for v in upper]+levels[m]
            assert len(senders)==len(level)
            for j,s in enumerate(senders):
                if i:
                    graph.add_edge(s,level[j])
                else:
                    graph.add_edge(s,level[j])
                    graph.add_edge(s,level[(j+1)%len(level)])
    return graph

for m in range(1,11):
    G=build(m,4)
    assert nx.is_strongly_connected(G) and not nx.number_of_selfloops(G)
    entropy=B=0
    for s in G:
        i=s[0]
        H=4<<i
        B+=H
        assert G.in_degree(s)==4
        row=sorted((1<<v[0] for v in G[s]),reverse=True)
        assert sum(row)==H
        prefix=0
        for j,w in enumerate(row,1):
            prefix+=w-1
            assert (prefix<<j)<=((H<<j)-H)
        h=sum(w*log2(H/w) for w in row)
        assert isclose(h/H,2-2**(-i-1) if i<m else 3-2**(-m))
        entropy+=h
    assert isclose(entropy,2*B)
    assert 2*(m+1)*len(G)<B
    print(m+1,'levels,',len(G),'vertices,',G.size(),'arrows, entropy / B =',entropy/B)

