"""Finite integer cuts and synthetic flows. No asymptotic verification."""
from collections import Counter
from itertools import combinations,product
from math import prod
from sympy import factorint
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in Q.values())==2*n
    edge={q:{int(r):int(r**e) for r,e in factorint(x+1).items()} for q,x in Q.items()}
    for q in Q:
        assert prod(row.get(q,1) for row in edge.values())==Q[q]*(2 if q==2 else 1)
    odd=set(Q)-{2}
    for size in range(len(odd)+1):
        for sub in combinations(odd,size):
            S=set(sub)
            incoming=prod(w for p,row in edge.items() if p not in S for q,w in row.items() if q in S)
            outgoing=prod(w for p in S for q,w in edge[p].items() if q not in S)
            assert incoming<=outgoing<2*incoming
            counts["odd cuts"]+=1
    parents=[[p for p in Q if q in edge[p]] for q in sorted(odd)]
    for chosen in product(*parents):
        parent=dict(zip(sorted(odd),chosen))
        unseen=odd.copy()
        marks=[]
        extra=1
        for first in odd:
            if parent[first]!=2:continue
            branch={first}
            while True:
                more={q for q in unseen-branch if parent[q] in branch}
                if not more:break
                branch.update(more)
            unseen-=branch
            v=max(branch,key=lambda q:edge[q][2])
            marks.append(v)
            while v!=2:
                extra*=Q[v]//edge[parent[v]][v]
                v=parent[v]
        unused=prod(Q[q]//edge[parent[q]][q] for q in odd)
        assert extra*prod(edge[q][2] for q in unseen)<2*unused
        counts["parent selections"]+=1
# Two simple unique prefixes enter a common set of three small vertices.
# Inject arbitrary circulations on the three pairs and the directed triangle.
small=range(3)
routes=[(i,) for i in small]+[(i,j) for i in small for j in small if i!=j]
cycles=[(0,1,0),(1,2,1),(2,0,2),(0,1,2,0)]
for paths in product(routes,repeat=2):
    if set(paths[0])&set(paths[1]): counts["overlapping route pairs"]+=1
    for finish in product((False,True),repeat=2):
        sink=Counter()
        source=Counter()
        base=Counter()
        for i,path in enumerate(paths,1):
            source[path[0]]+=i
            for x,y in zip(path,path[1:]):base[x,y]+=i
            if finish[i-1]:base[path[-1],3]+=i
            else:sink[path[-1]]+=i
        for residual in product(range(3),repeat=4):
            graph=base.copy()
            for cyc,amount in zip(cycles,residual):
                for x,y in zip(cyc,cyc[1:]):graph[x,y]+=amount
            for v in small:
                assert source[v]+sum(w for (x,y),w in graph.items() if y==v)==sink[v]+sum(w for (x,y),w in graph.items() if x==v)
            assert sum(w for (x,y),w in graph.items() if y==3)==3-sum(sink.values())
            counts["residual flow tests"]+=1
print(dict(counts))
