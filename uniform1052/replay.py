"""Check the integral elimination and its radical cover on every local cut
of the five examples. No floating point and no abc invocation."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod

def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n%p == 0:
            out[p] = out.get(p,0)+1
            n //= p
        p += 1 if p==2 else 2
    if n>1: out[n]=1
    return out

def solve(M,c):
    # Solve M^T w=c^T. All principal pivots must be positive.
    m=len(c)
    A=[[F(M[j][i]) for j in range(m)]+[F(c[i])] for i in range(m)]
    det=F(1)
    for i in range(m):
        pivot=A[i][i]
        assert pivot>0
        det*=pivot
        A[i]=[x/pivot for x in A[i]]
        for j in range(m):
            if j!=i:
                A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    assert det.denominator==1
    L=int(det)
    h=[L*r[-1] for r in A]
    assert all(0<=x<=L and x.denominator==1 for x in h)
    return L,list(map(int,h))

def check(n):
    f=factor(n)
    X={p:p**e for p,e in f.items()}
    assert prod(x+1 for x in X.values())==2*n
    a=f[2]
    u=n//(2**a*(2**a+1))
    Q=set(factor(u))
    supply={p:factor(x+1) for p,x in X.items()}
    assert set().union(*(supply[p] for p in f if p!=2))-{2}==Q
    ct=0
    nontrivial=0
    for p in f:
        targets=(Q if p!=2 else set(f)-{2})-{p}
        for size in range(len(targets)+1):
            for S in combinations(sorted(targets),size):
                c=[supply[p].get(j,0) for j in S]
                M=[[int(i==j)*f[j]-supply[i].get(j,0) for j in S] for i in S]
                L,h=solve(M,c)
                assert L<=prod(f[i] for i in S)
                assert all(sum(h[i]*M[i][j] for i in range(size))==L*c[j] for j in range(size))
                def rem(i):
                    return (X[i]+1)//prod(j**supply[i].get(j,0) for j in S)
                A=X[p]**L
                B=rem(p)**L*prod(rem(i)**w for i,w in zip(S,h))
                ratio=F(X[p]+1,X[p])**L*prod(F(X[i]+1,X[i])**w for i,w in zip(S,h))
                assert A<B and ratio==F(B,A)
                R=prod(set(f)-set(S))
                assert all(q in set(f)-set(S) for i in (p,)+S for q in factor(rem(i)))
                assert A%p==0 and R%p==0
                g=gcd(A,B)
                assert 1<=g<=B-A
                assert F(B-A,B)<=F(L,X[p]+1)+sum(F(w,X[i]+1) for i,w in zip(S,h))
                ct+=1
                nontrivial+=any(0<w<L for w in h)
    print(n, 'quotient support',len(Q),'cuts',ct,'fractional',nontrivial)
    return ct
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('total cuts',sum(check(n) for n in [6,60,90,87360,146361946186458562560000]))
