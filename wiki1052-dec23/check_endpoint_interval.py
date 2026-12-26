"""Finite tests for the endpoint interval. Python standard library."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()
for p in (2,3,5,7,11):
    seen={}
    classes=defaultdict(set)
    for length in range(5):
        for word in product((2,4,6,8),repeat=length):
            P,R=1,2
            for o in word:
                P*=o
                R+=P
                assert P<R<=2*P
            for u in range(1,32):
                if gcd(u,p)>1 or (p!=2 and u%2):continue
                for h in range(2,12):
                    terminal=u*p**h
                    X=terminal-1
                    for o in reversed(word):X=o*X-1
                    assert X-1==P*terminal-R
                    z=Fraction(P*terminal,R)
                    assert z<terminal<=2*z
                    assert seen.setdefault((u,z),h)==h
                    classes[z].add((u,h))
                    counts['words with endpoints']+=1
    counts['classes with multiple cofactors']+=sum(len(v)>1 for v in classes.values())
    counts['classes with different exponents']+=sum(len({h for u,h in v})>1 for v in classes.values())
    counts['sharp upper endpoints']+=sum(2*z==u*p**h for (u,z),h in seen.items())
assert min(counts.values())>0
print(dict(counts))
