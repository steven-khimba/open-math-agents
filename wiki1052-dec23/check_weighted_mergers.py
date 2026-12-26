"""Finite exact controls for WeightedMergers.md. No abc evaluation required."""
from collections import Counter
from itertools import combinations
from math import lcm, prod
from sympy import factorint, Matrix, Rational as Q, eye

s=Counter()
def subs(V):
    for k in range(len(V)+1):
        for S in combinations(V,k):yield set(S)

for n in (6,60,90,87360,146361946186458562560000):
    e={int(q):int(j) for q,j in factorint(n).items()}
    X={q:q**j for q,j in e.items()}
    f={v:factorint(x+1) for v,x in X.items()}
    assert prod(x+1 for x in X.values())==2*n
    assert all(sum(f[v].get(q,0) for v in X)==e[q]+int(q==2) for q in X)
    split={q for q in X if sum(q in f[v] for v in X)>1}
    def W(L):
        return Matrix(len(L),len(L),lambda i,j: Q(f[L[int(i)]].get(L[int(j)],0),e[L[int(j)]]))
    for V in subs(set(X)-{2}):
        if not V or any(set(f[v])-{2}-V for v in V):continue
        L=sorted(V)
        M=W(L)
        inv=(eye(len(L))-M).inv()
        assert all(t>=0 for t in inv)
        beta=inv*Matrix([f[v][2] for v in L])
        for v,r in zip(L,beta):
            a,b=map(int,r.as_numer_denom())
            assert (X[v]+1)**b<=2**a
            s['strict beta corrections']+=(X[v]+1)**b<2**a
        s['closed subsets']+=1
    for p in X:
        layers=[e[p]&-e[p]]
        for q,j in sorted(factorint(e[p]//layers[0]).items(),reverse=True):
            for _ in range(j):layers.append(layers[-1]*q)
        first={q:next(i for i,d in enumerate(layers) if (p**d+1)%q==0)
               for q in f[p] if q!=2}
        for k in (1,2,3,4):
            for K in (2,3,4,8):
                use=Counter()
                for i,a in enumerate(layers):
                    roots={q for q in first if first[q]==i}
                    Y=prod(q**f[p][q] for q in roots)
                    if i==0 and p!=2:Y*=2**f[p][2]
                    todo=[(p,(),0)]
                    U=set()
                    while todo:
                        v,path,t=todo.pop()
                        for q in (roots if v==p else f[v]):
                            if q in path or q in (2,p):continue
                            new=t+int(q in split)
                            if new>=k or (q in split and e[q]>K):continue
                            U.add(q)
                            todo.append((q,path+(q,),new))
                    use.update(U)
                    front=(roots|set().union(*(set(f[v]) for v in U)))-{2,p}-U
                    assert front<=split
                    if not U:continue
                    L=sorted(U)
                    M=W(L)
                    inv=(eye(len(L))-M).inv()
                    b=Matrix([[Q(f[p].get(q,0),e[q]) if q in roots else 0 for q in L]])
                    w=b*inv
                    assert all(0<x<=1 for x in w)
                    assert w==b+w*M
                    D=lcm(*(int(x.q) for x in w))
                    c={v:int(x*D) for v,x in zip(L,w)}
                    for q in U:
                        incoming=D*(f[p][q] if q in roots else 0)
                        assert incoming+sum(c[v]*f[v].get(q,0) for v in U)==c[q]*e[q]
                    left=Y**D*prod(Q(X[v]+1,X[v])**c[v] for v in U)
                    right=prod(q**(D*j) for q,j in factorint(Y).items() if q not in U)
                    right*=prod(q**(c[v]*j) for v in U for q,j in f[v].items() if q not in U)
                    assert left==right
                    s['retained systems']+=1
                    s['fractional weights']+=D>1
                    s['cyclic systems']+=any(inv[j,j]>1 for j in range(len(L)))
                    s['noninitial layers']+=i>0
                assert max(use.values(),default=0)<=K**(k-1)
                s['overlapping systems']+=any(v>1 for v in use.values())
                s['overlap bounds']+=1
assert all(s[key]>0 for key in ('fractional weights','cyclic systems','strict beta corrections'))
print(dict(s))

# Exercise the positional tests on abstract supplier graphs, including cycles.
# These check only reverse branching, position counts and greedy packing.
from random import Random
rng=Random(1052)
for _ in range(120):
    n=rng.randrange(9,26)
    incoming={q:set(rng.sample([v for v in range(n) if v!=q],rng.choice([1,1,1,2,2,3,4])))
              for q in range(1,n)}
    edges={v:[q for q in incoming if v in incoming[q]] for v in range(n)}
    e={q:len(inc)+rng.randrange(4) for q,inc in incoming.items()}
    split={q for q in incoming if len(incoming[q])>1}
    for caps in ((2,4,7),(2,2,3),(3,5),(2,3,4,6)):
        k=len(caps)
        use=Counter()
        bad=set()
        found={}
        for root in edges[0]:
            layer=set()
            todo=[((root,),0)]
            while todo:
                path,j=todo.pop()
                v=path[-1]
                j+=int(v in split)
                if v in split and e[v]>caps[j-1]:
                    bad.add(root)
                    continue
                if j==k:
                    found[root]=path
                    continue
                layer.add(v)
                todo.extend((path+(w,),j) for w in edges[v] if w not in path)
            use.update(layer)
        assert max(use.values(),default=0)<=caps[-1]**(k-1)
        assert len(bad)<=sum((caps[j-1] if j else 2)**j *
            sum(len(incoming[q]) for q in split if caps[j]<e[q]<=7) for j in range(k))
        chosen=[]
        for root,path in found.items():
            if root in bad:continue
            assert len(split.intersection(path))==k
            assert all(e[q]<=caps[j] for j,q in enumerate(v for v in path if v in split))
            if all(set(path).isdisjoint(t) for t in chosen):chosen.append(path)
        s['position checks']+=1
        s['medium discards']+=len(bad)
        s['selected paths']+=len(chosen)
assert s['selected paths']>0 and s['medium discards']>0
print({k:s[k] for k in ('position checks','medium discards','selected paths')})
