"""Exact controls for the chain inequality, including large artificial valuations."""
from itertools import product
from math import prod
from collections import Counter
from sympy import factorint
def v(x):
    assert x>0
    return (x & -x).bit_length()-1
counts=Counter()
def check(X,rows,w,label):
    assert (X-1)%2**w==0
    for marks in range(1<<(len(rows)-1)):
        k=S=0
        W=V=1
        for i,(I,O) in enumerate(rows):
            W*=I
            marked=i==len(rows)-1 or (marks>>i)&1
            V*=O>>v(O) if marked else O
            if not marked: continue
            h=v(O)
            A,B,C=O>>h,1,I
            for J,U in reversed(rows[:i]):
                A,B,C=U*A,U*B+C,J*C
            assert (C*X+B)%(A<<h)==0 and A==V<<S and C==W
            if i==len(rows)-1: assert C*X+B==A<<h
            assert (B+C)%2**min(S+h,w)==0 and B+C<=4*A*C
            k+=1
            S+=h
        assert 2**w<=X<=2**S*V
        assert 2**w<=(4*W*V)**k*V
        counts[label]+=1
        counts['nontrivial modulus']+=w>=2
        counts['multiple marks']+=k>=2
        counts['extra input']+=W>1
for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(x+1 for x in Q.values())==2*n
    a=v(n)
    E={q:{int(r):int(r**e) for r,e in factorint(x+1).items()} for q,x in Q.items()}
    def walk(path,X,incoming,rows):
        q=path[-1]
        I=Q[q]//incoming
        check(X,rows+[(I,Q[q]+1)],v(a),'actual')
        for r,y in E[q].items():
            if r!=2 and r not in path:
                walk(path+[r],X,y,rows+[(I,(Q[q]+1)//y)])
    for q,X in E[2].items(): walk([q],X,X,[])
for w,m,inputs in product([2,4,8,16,32,64,128],[1,3,7],product([1,3],repeat=5)):
    X=x=1+(m<<w)
    rows=[]
    for I in inputs:
        z=x*I+1
        if z>>v(z)==1: break
        rows.append((I,1<<v(z)))
        x=z>>v(z)
    check(X,rows+[(1,x+1)],w,'synthetic')
print(dict(counts))
assert min(counts.values())>0
