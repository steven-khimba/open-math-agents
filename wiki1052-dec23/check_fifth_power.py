"""Finite supplier and accounting tests. No asymptotic or geometric claim."""
from math import prod
from itertools import combinations
from sympy import factorint
from fractions import Fraction
from collections import Counter
tests=Counter()
def check(X, root, numerical):
    edges={p:factorint(t+1) for p,t in X.items()}
    S=set(edges[root])-{2}
    T=set(X)-S-{root}
    R={p for p in T if all(p not in edges[s] for s in S)}
    deep={p for p in R if all(p not in edges[s] for s in T-R)}
    W=prod((X[p]+1)//(2**edges[p].get(2,0)) for p in R)
    if numerical:
        n=prod(X.values())
        assert prod(x+1 for x in X.values())==2*n
        A=lambda U: prod(Fraction(X[p]+1,X[p]) for p in U)
        binary=lambda U:prod(2**edges[p].get(2,0) for p in U)
        Z=prod(l**b for p in T for l,b in edges[p].items() if l!=2 and l not in R)
        assert n*binary(S)*A(T)*A(R)==2*X[root]**2*prod(X[p] for p in S)*Z*W*binary(R)
        print(n, 'R',sorted(R),'deep',sorted(deep))
    for k in range(min(4,len(deep))+1):
        for B in combinations(deep,k):
            M=prod(X[p] for p in B)
            assert W%M==0
            tests['selections']+=1
            if B: tests['nonempty']+=1
            for p in B:
                if X[p]!=p: continue
                parents=[q for q in R if p in edges[q]]
                assert len(parents)==1
                y=parents[0]
                if X[y]==y: assert y>p
                if y not in B and any(y in edges[q] for q in R):
                    assert (W//M)%y==0
                    tests['outside supplier charged']+=1
for n in (6,60,90,87360,146361946186458562560000):
    check({p:p**e for p,e in factorint(n).items()},2,True)
# Synthetic trees rooted at 2^a. Keep only complete simple incoming edges
# and discard roots with duplicate prime supplies anywhere in the tree.
for a in range(5,90):
    X={2:2**a}
    todo=[2]
    valid=True
    while valid and todo:
        p=todo.pop()
        for q,e in factorint(X[p]+1).items():
            if q==2: continue
            if q in X or e>1:
                valid=False
                break
            X[q]=q
            todo.append(q)
    if valid:
        tests['synthetic trees']+=1
        check(X,2,False)
# Additional chains use an artificial root row 2q-1, with no power
# constraint at that root. Every subsequent row is an odd prime.
from sympy import primerange, isprime
for leaf in primerange(3,120):
    chain=[leaf]
    for _ in range(7):
        parent=next((2**j*chain[-1]-1 for j in range(1,80)
                     if isprime(2**j*chain[-1]-1)),None)
        if parent is None: break
        chain.append(parent)
    if len(chain)>=6:
        check({2:2*chain[-1]-1,**{p:p for p in chain}},2,False)
        tests['artificial chains']+=1
print(tests)
assert tests['outside supplier charged']>0
