"""Arithmetic controls for the size ledger and the compressed path equation."""
from collections import Counter
from itertools import combinations
from fractions import Fraction
from math import prod
from random import Random
from sympy import factorint
counts=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    a=f[2]
    Q={p:p**e for p,e in f.items()}
    edge={p:{r:r**v for r,v in factorint(x+1).items()} for p,x in Q.items()}
    S=set(edge[2])
    T=set(f)-S-{2}
    Y=2**a+1
    V=prod(Q[q] for q in S)//Y
    binary=prod(edge[q][2] for q in S)
    abundance=prod(Fraction(Q[q]+1,Q[q]) for q in T)
    eligible=sorted(r for r in T if all(r not in edge[s] for s in S))
    for k in range(len(eligible)+1):
        for R in combinations(eligible,k):
            Z=prod(v for q in T for r,v in edge[q].items() if r!=2 and r not in R)
            M=prod(Q[q] for q in R)
            assert prod(Q[q]+1 for q in T)*binary==2**(a+1)*M*Z
            assert n*binary*abundance==2**(2*a+1)*Y*V*M*Z
            counts['ledgers']+=1
    def visit(path,A,B,C):
        p=path[-1]
        assert A*Q[p]==B*Q[path[0]]+C
        assert A*(Q[p]+1)==B*Q[path[0]]+(C+A)
        assert C<=len(path)*A*B
        counts['path segments']+=1
        for r,v in edge[p].items():
            if r==2 or r in path: continue
            o=(Q[p]+1)//v
            i=Q[r]//v
            visit(path+[r],A*o,B*i,i*(C+A))
    for p in f: visit([p],1,1,0)
rng=Random(1052)
for _ in range(500):
    A=B=1
    C=0
    x=Fraction(rng.randrange(1,100))
    y=x
    for j in range(1,51):
        i,o=rng.randrange(1,20),rng.randrange(1,20)
        y=i*(y+1)/o
        A,B,C=A*o,B*i,i*(C+A)
        assert A*y==B*x+C and C<=j*A*B
        counts['synthetic steps']+=1
print(dict(counts))
