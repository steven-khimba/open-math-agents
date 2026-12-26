"""Finite bookkeeping and local identities only. No effective Vojta cutoff."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod
from sympy import factorint, n_order

def order(n,p):
    assert n>0
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

cnt=Counter()
for n in [6,60,90,87360,146361946186458562560000]:
    E=factorint(n)
    X={q:q**e for q,e in E.items()}
    a=E[2]
    Y=2**a+1
    seeds=factorint(Y)
    t={r:order(x+1,2) for r,x in X.items() if r!=2}
    assert sum(t.values())==a+1
    incoming={r:[] for r in t}
    for r in t:
        assert t[r]==(order(r+1,2) if E[r]%2 else 1)
        assert 2**t[r]<=r+1
    for q in seeds:
        d=int(n_order(2,q))//2
        assert (2**d+1)%q==0 and a%d==0 and (a//d)%2
        assert not any((2**j+1)%q==0 for j in range(1,d))
        cnt['seed orders']+=1
        for r in factorint(X[q]+1):
            if r==2:
                continue
            assert r in t
            incoming[r].append(q)
            cnt['two-step incidences']+=1
    for assignment in product(*[[None]+L for L in incoming.values()]):
        buckets={q:[] for q in seeds}
        for r,q in zip(incoming,assignment):
            if q is not None:
                buckets[q].append(r)
        if any(len(L)>1 and E[q]>1 for q,L in buckets.items()):
            continue
        selected=set()
        for q,L in buckets.items():
            assert not selected.intersection(L)
            selected.update(L)
            assert (X[q]+1)%prod(L)==0
            if E[q]==1:
                assert prod(L)<=q+1
        assert sum(t[r] for r in selected)+sum(t[r] for r in t.keys()-selected)==a+1
        cnt['assignments']+=1

# Test the local gcd and cancellation identities, without assuming
# that the asymptotic savings hold at any of these small values.
for p in (2,3,5,7):
    for a in range(1,14):
        P=p**a
        for q in factorint(P+1):
            for b in (1,2,3,4):
                u=q**b
                dx=Fraction(p,q)
                assert dx-Fraction(b*u,u+1)*dx/b==dx/(u+1)
                for y in (u+1,(u+1)**2):
                    assert gcd(y,q)==1
                    for c in (Fraction(1,2),Fraction(3,4),Fraction(2,7)):
                        R=q*c*Fraction(y+1,y)
                        assert y<=R.denominator*c.numerator
                        cnt['denominator inequalities']+=1
                for l in factorint(P+1):
                    if l!=q and (u+1)%l and order(P+1,l)==1:
                        assert gcd((u+1)*q,l)==1
                        cnt['simple other contacts']+=1
print(dict(cnt))
