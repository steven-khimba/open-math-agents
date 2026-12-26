"""Finite payment identities and distinct-depth inequalities, without asymptotics."""
from itertools import combinations
from math import gcd, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

def subsets(rows):
    for k in range(len(rows)+1):
        yield from combinations(rows,k)

for n in (6,60,90,87360,146361946186458562560000):
    f = factorint(n)
    b = 2**f[2]
    odd = [int(p**e) for p,e in f.items() if p!=2]
    rows = [b]+odd
    w = {(x,y):gcd(x+1,y) for x in rows for y in odd}
    t = {x:(x+1)&-(x+1) for x in odd}
    assert prod(t.values()) == 2*b
    for y in odd:
        assert prod(w[x,y] for x in rows)==y
        assert sum(w[x,y]>1 for x in rows)<=next(iter(factorint(y).values()))
    count = 0
    for D in subsets(odd):
        # The smallest possible omitted cost for each next layer
        # keeps every available payment to that layer.
        total = prod(x+1 for x in D)
        possible = [y for y in odd if any(w[x,y]>1 for x in D)]
        for R in subsets(possible):
            keep = prod(w[x,y] for x in D for y in R)
            assert prod(R)%keep==0
            cost,rem = divmod(total, keep*prod(t[x] for x in D))
            assert rem==0 and prod(D)<=2*b*prod(R)*cost
            count+=1
    print(n,count)
