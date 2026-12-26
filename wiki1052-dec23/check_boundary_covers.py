"""Finite controls for BoundaryCovers.md, without testing any asymptotic assumption."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random
from sympy import factorint

stats = Counter()
rng = Random(1052)

def check_tree(values, edges):
    """edges[v] gives pairs child, payment. Root is zero. Children have larger index."""
    n = len(values)
    L, I = list(x+1 for x in values), [1]*n
    for v,row in enumerate(edges):
        for w,payment in row:
            assert v<w and L[v]%payment==0 and values[w]%payment==0
            L[v]//=payment
            I[w]=values[w]//payment
    assert prod(L)==values[0]*prod(I)*prod(F(x+1,x) for x in values)
    back = [0]*n
    for v in reversed(range(n)):
        back[v]=L[v]*prod(F(back[w],I[w]) for w,_ in edges[v])-1
    assert back==values
    stats['reconstructed rows']+=n
    if max(I)>1:stats['trees with missing input']+=1

# Every simple directed path among full powers in these actual examples.
for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p)**j for p,j in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    factors={v:factorint(x+1) for v,x in X.items()}
    todo=[([v],[]) for v in X]
    while todo:
        path,paid=todo.pop()
        v=path[-1]
        check_tree([X[u] for u in path],[[(i+1,b)] for i,b in enumerate(paid)]+[[]])
        stats['example paths']+=1
        for w,e in factors[v].items():
            if w not in path and X[w]%(w**e)==0:
                todo.append((path+[int(w)],paid+[int(w)**e]))

# Forward integer trees, not examples of unitary perfect numbers.
for _ in range(1200):
    X=[rng.choice([3,5,7,11,13])**rng.randint(2,10)]
    edges=[[]]
    for v in range(10):
        if v>=len(X):break
        for p,e in factorint(X[v]+1).items():
            if p==2 or len(X)>=10 or rng.randrange(5)==0:continue
            power=int(p)**int(e)
            edges[v].append((len(X),power))
            X.append(power*rng.choice([1,1,1,int(p)]))
            edges.append([])
    check_tree(X,edges)
    stats['integer trees']+=1

for _ in range(150):
    h=rng.randint(9,26)
    T=range(rng.randint(2,9))
    heights=sorted(rng.randint(1,100) for _ in range(h))
    U=[set(rng.sample(T,rng.randint(1,len(T)))) for _ in heights]
    first={}
    marked=set()
    for i,targets in enumerate(U):
        for q in targets:
            if q not in first:
                first[q]=i
                marked.add(i)
    assert len(marked)<=len(T)
    for i,targets in enumerate(U):
        if i in marked:continue
        for k in range(1,min(3,len(targets))+1):
            for R in combinations(targets,k):
                J={first[q] for q in R}
                assert len(J)<=k and max(J)<i and max(heights[j] for j in J)<=heights[i]
                assert set(R)<=set.union(*(U[j] for j in J))
                stats['witness selections']+=1
    for q in T:
        b=[rng.randrange(H+1) if q in row else 0 for H,row in zip(heights,U)]
        M=sum(b)+rng.randint(1,30)
        for C in (1,2,5,10):
            normalised=sum(F(t,H) for t,H in zip(b,heights) if M<=C*H)
            assert normalised<=C
            stats['normalised capacities']+=1
print(dict(stats))
