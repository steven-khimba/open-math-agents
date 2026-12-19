"""Exact rational checks for all downstream closed subsets of the five examples."""
from fractions import Fraction as F
from itertools import combinations
from math import prod,lcm
from replay import factor

def solve(M,c):
    # Solve M z = c without imposing an external input at internal vertices.
    k=len(c)
    A=[list(map(F,row))+[F(b)] for row,b in zip(M,c)]
    det=F(1)
    for i in range(k):
        pivot=A[i][i]
        assert pivot>0
        det*=pivot
        A[i]=[x/pivot for x in A[i]]
        for j in range(k):
            if i!=j:
                A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    assert det.denominator==1
    return int(det),[row[-1] for row in A]

def check(n):
    f=factor(n)
    X={p:p**e for p,e in f.items()}
    assert prod(x+1 for x in X.values())==2*n
    a={p:factor(x+1) for p,x in X.items()}
    odd=sorted(set(f)-{2})
    counts=[0,0,0]
    for k in range(len(odd),0,-1):
        for S in combinations(odd,k):
            if any(set(a[p])-{2}-set(S) for p in S): continue
            M=[[(f[p] if p==q else 0)-a[p].get(q,0) for q in S] for p in S]
            u=[sum(a[p].get(q,0) for p in f if p not in S) for q in S]
            c=[a[p][2] for p in S]
            det,z=solve(M,c)
            for q,t in zip(S,z):
                assert 2**t.numerator>q**t.denominator
            assert all(sum(x*t for x,t in zip(row,z))==b for row,b in zip(M,c))
            assert sum(b*t for b,t in zip(u,z))==sum(c)
            assert det%lcm(*(t.denominator for t in z))==0
            if k==len(odd): full=dict(zip(S,z))
            assert all(full[p]==t for p,t in zip(S,z))
            A=prod(F(X[p]+1,X[p]) for p in S)
            assert 1<A<2 and A*prod(p**b for p,b in zip(S,u))==2**sum(c)
            counts[0]+=1
            counts[1]+=sum(b>0 for b in u)>1
            counts[2]+=any(b>1 for b in u)
    print(n,counts,'denominator',lcm(*(t.denominator for t in full.values())))
    return counts

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('closed sets, several input bases, repeated input')
    print('total',*map(sum,zip(*(check(n) for n in [6,60,90,87360,146361946186458562560000]))))
