"""Finite tests for order groups and the passage to a matching."""
from math import prod, factorial
from collections import Counter
from fractions import Fraction as Q
from sympy import factorint, n_order
stats=Counter()
def split(x,p):
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e,x
def matching(xs):
    used=set()
    left=set()
    for i,x in enumerate(xs):
        avail=set(factorint(x)) - used
        if avail:
            used.add(min(avail))
            left.add(i)
    assert len(used)==len(left)
    assert all(set(factorint(x))<=used for i,x in enumerate(xs) if i not in left)
    stats['matches']+=len(left)
    stats['covered']+=len(xs)-len(left)
for d in range(2,121):
    k,m=split(d,2)
    if d%3==0 or len(factorint(m))>1: continue
    D=int(n_order(3,d))
    Y=2**d+1
    b=d//max(factorint(m)) if m>1 else 0
    F=Y//(2**b+1) if b else Y
    raw={q:e for q,e in factorint(Y).items() if n_order(2,q)==2*d}
    corr=F//prod(q**e for q,e in raw.items())
    assert corr==1 or corr==max(factorint(m))
    stats['corrected']+=corr!=1
    for extra in [0,1,2]:
        seen=set()
        V=prod(q**extra for q in raw)
        X=[q**(e+extra) for q,e in raw.items()]
        A=prod(Q(x+1,x) for x in X)
        R=Q(corr*prod(x+1 for x in X),V*2**(d-b))
        assert R==A*Q(F,2**(d-b))
        if b: assert R*Q(2**b+1,2**b)==A*Q(Y,Y-1)
        for x in X:
            h,B=split((x+1)//2,3)
            assert (B*3**h-1)%d==0
            if h<D:
                assert B not in seen
                seen.add(B)
        assert prod(seen)>=factorial(len(seen))
        stats['layers']+=1
        stats['cofactors']+=len(seen)
# Synthetic admissible small cofactors, including ties across order intervals.
for d in range(5,400):
    if d%3==0: continue
    D=int(n_order(3,d))
    xs=[pow(3,-i,d) for i in range(D)]
    assert len(set(xs))==D and all(pow(3,i+D,d)*x%d==1 for i,x in enumerate(xs))
    matching([x for x in xs if x%3 and x%4])
print(dict(stats))
