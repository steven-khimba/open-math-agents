"""Finite tests of the matching, capacity and path partition, independent of geometry."""
from math import prod
from collections import Counter
import networkx as nx
from sympy import factorint

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def weight(edges):
    G = nx.Graph()
    for u,v,t in edges:
        G.add_edge(('u', u), ('v', v), weight=t)
    pairs = nx.max_weight_matching(G)
    return sum(G[u][v]['weight'] for u, v in pairs)

def brute(edges):
    def rec(i,used,paid):
        if i==len(edges):
            return 0
        u,v,t=edges[i]
        m=rec(i+1,used,paid)
        if u not in used and v not in paid:
            m=max(m,t+rec(i+1,used|{u},paid|{v}))
        return m
    return rec(0,set(),set())

def partition(w,cycle,L):
    n=len(w)
    if n<=2*L:
        return
    costs=[sum(w[j::L]) for j in range(L)]
    j=min(range(L),key=costs.__getitem__)
    assert costs[j]*L<=sum(w)
    removed=set(range(j,n,L))
    G=nx.Graph()
    for i in range(n):
        if i not in removed:
            G.add_edge(i,(i+1)%n if cycle else i+1)
    assert nx.is_forest(G)
    assert max(map(len,nx.connected_components(G)))<=2*L
    assert sum(w[i] for i in removed)==costs[j]

for n in [6,60,90,87360,146361946186458562560000]:
    e={int(p):int(k) for p,k in factorint(n).items()}
    assert prod(p**k+1 for p,k in e.items())==2*n
    a=e[2]
    odd=set(e)-{2}
    S={v for v in odd if pow(2,a,v)==v-1}
    V=odd-S
    t={v:((v**e[v]+1)&-(v**e[v]+1)).bit_length()-1 for v in odd}
    assert sum(t.values())==a+1
    assert all(t[v]<=2 for v in S)
    u=prod((v+1)//2**t[v] for v in V)
    assert all((v+1)%2**t[v]==0 for v in V)
    assert u*2**(a+1)*prod(S) == prod(odd)*2**sum(t[v] for v in S)*prod(v+1 for v in V)//prod(V)
    E=[(y,z,t[z]) for y in V for z in V if pow(y,e[y],z)==z-1]
    assert weight(E)==brute(E)
    print(n, 'a', a, 'nonseed edges',len(E),'matched bits',weight(E))
counts=Counter()
for mask in range(1<<12):
    E=[(i,j,2**j) for k,(i,j) in enumerate((i,j) for i in range(4) for j in range(4) if i!=j) if mask>>k&1]
    assert weight(E)==brute(E)
    counts['graphs']+=1
for n in range(5,89):
    for L in range(2,min(12,(n+1)//2)):
        for cycle in [True,False]:
            for w in [[1]*n, [1+(i*i+17*i)%43 for i in range(n)], [2**i for i in range(n)]]:
                partition(w,cycle,L)
                counts['long paths and cycles']+=1
print(dict(counts))
