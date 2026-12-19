"""Exact synthetic flow controls for SupplierProduct. No primality assumptions."""
from itertools import product,combinations_with_replacement
from fractions import Fraction as F
from math import prod
from collections import Counter
from replay import solve
def check(n):
    stats=Counter()
    opts=[list(c for d in (2,3) for c in combinations_with_replacement(
        [x for x in range(-1,n) if x!=i],d)) for i in range(n)]
    for cols in product(*opts):
        M=[[c.count(i) for c in cols] for i in range(n)]
        T=[[len(cols[i]) if i==j else -M[i][j] for j in range(n)] for i in range(n)]
        def cut(mask):
            R=set()
            while True:
                A=R|{i for i,c in enumerate(cols) if not mask>>i&1 and any(x==-1 or x in R for x in c)}
                if A==R:break
                R=A
            return R,[sum(x==-1 or x in R for x in cols[i]) if mask>>i&1 else 0 for i in range(n)]
        if len(cut(0)[0])!=n:continue
        delta,_=solve(T,[0]*n)
        # Exact potential with positive losses, obtained by elimination.
        a=[[F(x) for x in row]+[F(i+1)] for i,row in enumerate(T)]
        for i in range(n):
            a[i]=[x/a[i][i] for x in a[i]]
            for j in range(n):
                if i!=j:a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
        v=[x[-1] for x in a]
        out=[sum(v[j]*M[i][j] for j in range(n)) for i in range(n)]
        assert all(v[i]*len(cols[i])==out[i]+i+1 for i in range(n))
        stats['graphs']+=1
        for K in (F(1,2),F(1),F(3)):
            w=[min(1,K*(i+1)/x) if x else 1 for i,x in enumerate(out)]
            D=[sum(w[i]*M[i][j] for i in range(n)) for j in range(n)]
            assert prod(max(1,d/(1+K)) for d in D)<=delta
            for mask in range(1,1<<n):
                R,b=cut(mask)
                S=[i for i in range(n) if mask>>i&1]
                flux=sum(b[i]*v[i] for i in S)
                assert flux==sum(i+1+sum(M[i][j]*v[j] for j in R) for i in range(n) if i not in R)
                assert sum(D[i]*v[i] for i in S)<=(1+K)*flux
                assert any(D[i]<=(1+K)*b[i] for i in S)
                stats['cuts']+=1
    print(n,stats)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for n in (1,2,3):check(n)
