"""Small exact checks for branching, trapped components and chain encodings."""
from sympy import factorint
from math import prod
from fractions import Fraction as F
from itertools import product
from collections import Counter
stats=Counter()
def check(tree,t):
    # tree is a parent array with root 0
    ch=[[j for j in range(1,len(tree)) if tree[j]==i] for i in range(len(tree))]
    def sub(v):
        return t[v]+sum(sub(u) for u in ch[v])
    B=list(map(sub,range(len(tree))))
    def ac(v):
        return [(v,)]+[sum(z,()) for z in product(*(ac(u) for u in ch[v]))]
    chains=[]
    def visit(v):
        chain=[]
        while True:
            chain.append(v)
            if len(ch[v])!=1:break
            v=ch[v][0]
        chains.append(chain)
        for u in ch[v]:visit(u)
    visit(0)
    leaves=sum(not kids for kids in ch)
    assert len(chains)<=2*leaves-1
    ants=ac(0)
    stats['trees']+=1
    stats['antichains']+=len(ants)
    for x in (F(1),F(5,2),F(B[0]),F(8)):
        h=[int(b/x+F(1,2)) for b in B]
        C=max(1,max(sum(h[v] for v in A) for A in ants))
        Q=max(sum(abs(B[v]-x*h[v]) for v in A) for A in ants)
        words=set()
        for A in ants:
            bits=''
            for chain in chains:
                stop=set(chain).intersection(A)
                if not stop:
                    bits+='0'
                else:
                    v,=stop
                    e=(B[v]-x*h[v])//1
                    bits+='1'+'1'*h[v]+'0'+str(int(e<0))+'1'*abs(e)+'0'
            assert bits not in words
            assert len(bits)<=6*leaves+C+Q
            words.add(bits)
        assert leaves<=C+Q
        assert sum(F(1,2**len(w)) for w in words)<=1
    v=max(range(len(t)),key=t.__getitem__)
    ancestors={v}
    while v:
        v=tree[v]
        ancestors.add(v)
    assert max(sum(abs(B[u]-max(t)*(u in ancestors)) for u in A) for A in ants)<=B[0]-max(t)
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    X={p:p**e for p,e in f.items()}
    incoming={q:{p:q**e for p,x in X.items() if (e:=factorint(x+1).get(q,0))} for q in f if q!=2}
    for q in incoming:assert prod(incoming[q].values())==X[q]
    for parents in product(*(list(a) for a in incoming.values())):
        parent=dict(zip(incoming,parents))
        reach=[2]
        for p in reach:
            reach.extend(q for q,r in parent.items() if r==p)
        trapped=set(X)-set(reach)
        stats['parent_selections']+=1
        stats['trapped']+=bool(trapped)
        loss=prod(X[q]//incoming[q][parent[q]] for q in parent)
        assert prod(incoming[q][2] for q in parent if parent[q]==2)*loss>=X[2]+1
        tax=prod(2**factorint(X[q]+1)[2] for q in trapped)
        assert tax<2*loss
        for r in reach[1:]:
            if parent[r]!=2:continue
            nodes=[r]
            for p in nodes:nodes.extend(q for q in parent if parent[q]==p)
            check([None]+[nodes.index(parent[q]) for q in nodes[1:]],
                  [factorint(X[q]+1)[2] for q in nodes])
for n in range(1,8):
    for par in product(*(range(j) for j in range(1,n))):
        check([None,*par],[1+(i*3+n)%5 for i in range(n)])
print(dict(stats))
