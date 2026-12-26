"""Finite integer controls only. No test of asymptotic statements."""
from collections import Counter
from math import prod
from fractions import Fraction
from sympy import factorint
if not __debug__:
    raise RuntimeError("Assertions required")
def v2(x):
    return (x & -x).bit_length()-1
counts=Counter()
for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    seeds=set(factorint(X[2]+1))
    odd=set(X)-{2}
    assert seeds<=odd
    t={p:v2(X[p]+1) for p in odd}
    assert sum(t.values())==v2(n)+1
    assert all(p%8!=7 and t[p]<=2 for p in seeds)
    assert all(2**t[p]<=p+1 for p in odd)
    assert prod(X)==2*prod(seeds)*2**(v2(n)+1-sum(t[p] for p in seeds))*prod(
        Fraction(p,2**t[p]) for p in odd-seeds)
    counts['examples']+=1
    counts['odd rows']+=len(odd)
for a in range(1,121):
    for p in factorint(2**a+1):
        p=int(p)
        assert p%8!=7
        for e in range(1,10):
            assert v2(p**e+1)==(v2(p+1) if e%2 else 1)<=2
            counts['seed valuations']+=1
for d in range(1,121):
    for m in range(1,d+1):
        if 2*m>d:
            assert d//m==1
            counts['degree comparisons']+=1
print(dict(counts))
