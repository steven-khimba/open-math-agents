"""Exact radical savings on all retained subsequences of simple odd paths."""
from collections import Counter
from math import prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
counts = Counter()
for n in (6,60,90,87360,146361946186458562560000):
    X = {int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values()) == 2*n
    pay = {p:factorint(x+1) for p,x in X.items()}
    def check(path):
        counts['paths'] += 1
        for mask in range(1 << (len(path)-1)):
            keep = [0]+[i for i in range(1,len(path)) if mask >> (i-1)&1]
            support = set()
            for i in keep:
                support.update(pay[path[i]])
                support.add(path[i])
            raw = prod(path[i]*(X[path[i]]+1) for i in keep)
            saving = 2**(pay[path[0]][2]-1)
            for r,s in zip(keep,keep[1:]):
                v = path[s-1]
                m = pay[path[s]][v]
                saving *= v**(m-int(s>r+1))
                counts['gaps' if s>r+1 else 'adjacent'] += 1
            assert raw % (prod(support)*saving) == 0
            counts['subsequences'] += 1
        for p in X:
            if p != 2 and p not in path and path[-1] in pay[p]:
                check(path+[p])
    for p in X:
        if p != 2:
            check([p])
print(dict(counts))
