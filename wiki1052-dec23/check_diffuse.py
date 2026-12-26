"""Exact controls for local congruence counts and the global product ledger."""
from collections import Counter
from itertools import product
from math import gcd,prod,factorial
from fractions import Fraction
from sympy import factorint
C=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    a=f[2]
    X={p:p**e for p,e in f.items() if p!=2}
    S=set(factorint(2**a+1))
    T=set(X)-S
    B={p:(x+1)&-(x+1) for p,x in X.items()}
    H={p:(x+1)//B[p] for p,x in X.items()}
    A=prod(Fraction(x+1,x) for x in X.values())
    assert max(B[p] for p in S)<=4
    choices={}
    for r in T:
        pay={p for p in X if H[p]%r==0}
        choices[r]=sorted(pay&S or pay)
    for parents in product(*choices.values()):
        row=H.copy()
        for p,r in zip(parents,T):
            assert row[p]%r==0
            row[p]//=r
        for p,r in zip(parents,T):
            assert (r+1)%B[r]==0
            row[p]*=(r+1)//B[r]
        cost=prod(row.values())*prod(Fraction(r,r+1) for r in T)
        assert n*A*prod(B[p] for p in S)==2**(3*a+2)*cost
        for H0 in range(1,a+2):
            w=sum(B[r]<=2**H0 for r in T)
            u,v=divmod(w,H0)
            assert n*(a+2)*prod(B[p] for p in S)>=2**(3*a+1)*factorial(u)**H0*(u+1)**v
            C['cutoffs']+=1
        C['ledgers']+=1
# Test the residue estimate on every dyadic interval of U, even when
# d is a power of two. L bounds U*b. Each U fixes a class of b mod d/g.
for d in range(1,151):
    for j in (1,2):
        for t in (1,2,3,5,8,11):
            v=2**t
            g=gcd(2**(j-1)*v,d)
            for A in (1,2,4,8,16,32):
                L=1024
                pairs=[]
                for U in range(A,2*A):
                    bs=[b for b in range(1,L//U+1)
                        if (2**(j-1)*U*(v*b-1)-1)%d==0]
                    if bs:
                        assert (2**(j-1)*U+1)%g==0
                        assert j==1 or g==1
                        assert all((b-bs[0])%(d//g)==0 for b in bs)
                    pairs.extend((U,b) for b in bs)
                assert len(pairs)*d<=4*(A*d+L)
                C['dyadic counts']+=1
                C['pairs']+=len(pairs)
print(C)
