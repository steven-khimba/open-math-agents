"""Exact finite cut and overlap identities. No asymptotic threshold assumed."""
from fractions import Fraction
from itertools import combinations
from math import prod
from replay import factor

def check(n):
    f=factor(n)
    X={p:p**e for p,e in f.items()}
    assert prod(x+1 for x in X.values())==2*n
    a={p:factor(x+1) for p,x in X.items()}
    odd=set(f)-{2}
    edges=[(p,r,r**e) for p in f for r,e in a[p].items() if r!=2]
    P={}
    chosen={}
    for k in range(len(odd)+1):
        for ss in combinations(sorted(odd),k):
            S=frozenset(ss)
            I=prod(w for p,r,w in edges if p not in S and r in S)
            V=prod(w for p,r,w in edges if p in S and r not in S)
            A=prod(Fraction(X[p]+1,X[p]) for p in S)
            c=sum(a[p][2] for p in S)
            assert I*A==2**c*V and k<=c
            P[S]=I*V
            for q in S:
                d=sum(a[p].get(q,0) for p in f if p not in S)
                if d:
                    score=I*V//q**d
                    if (q,d) not in chosen or (score,k)<chosen[q,d][:2]:
                        chosen[q,d]=score,k,S
    pairs=0
    for S,T in combinations(P,2):
        J=S&T
        W=prod(w for p,r,w in edges if (p in J and r not in S|T) or
               (r in J and p not in S|T))
        assert P[S]*P[T]==P[S-J]*P[T-J]*W**2
        pairs+=1
    for ((q,d),(s,_,S)),((r,e),(t,_,T)) in combinations(chosen.items(),2):
        if q not in T and r not in S and s<r and t<q: assert not S&T
    print(n,len(P),'cuts',pairs,'pairs')
    return len(P),pairs

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('total',*map(sum,zip(*(check(n) for n in [6,60,90,87360,146361946186458562560000]))))
