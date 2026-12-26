from sympy import factorint
from math import prod
from itertools import product
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    Q={p:p**e for p,e in f.items()}
    edge={p:factorint(x+1) for p,x in Q.items()}
    assert prod(x+1 for x in Q.values())==2*n
    odd=sorted(set(f)-{2})
    incoming={q:{p:q**e[q] for p,e in edge.items() if q in e} for q in odd}
    assert all(prod(incoming[q].values())==Q[q] for q in odd)
    assert sum(edge[q][2] for q in odd)==f[2]+1
    simple={q:next(iter(incoming[q])) for q in odd if f[q]==1}
    def path(q,parent):
        nodes=[]
        while q!=2:
            if q in nodes or q not in parent: return []
            nodes.append(q)
            q=parent[q]
        return nodes
    def retain(paths,k):
        chosen=set()
        for root in {x[-1] for x in paths.values() if x}:
            ordered=sorted((q for q,x in paths.items() if x and x[-1]==root),
                           key=lambda q:(-edge[q][2],q))
            chosen.update(ordered[:k])
        return chosen
    def mass(marked):
        return sum(edge[q][2] for q in marked)
    canonical={q:path(q,simple) for q in odd}
    deficits=[f[2]+1-mass(retain(canonical,k)) for k in (1,2,3)]
    trees=0
    for tup in product(*(incoming[q] for q in odd)):
        parent=dict(zip(odd,tup))
        paths={q:path(q,parent) for q in odd}
        if not all(paths.values()): continue
        trees+=1
        for k in (1,2,3):
            marks=retain(paths,k)
            cut={q for q in marks if any(f[y]>1 for y in paths[q])}
            assert all(paths[q]==canonical[q] for q in marks-cut)
            assert deficits[k-1]<=f[2]+1-mass(marks)+mass(cut)
    assert trees
    print(n, 'trees',trees,'simple deficits',deficits)
