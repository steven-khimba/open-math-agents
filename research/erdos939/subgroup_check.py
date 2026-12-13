"""Recompute the signed subgroup by closure, then test the odd ratios directly."""
from ast import literal_eval
from itertools import combinations
from math import gcd
P=[59,67,71,73,79,83,89,97]
W=6814407600
assert W==16*9*25*7*11*13*31*61 and pow(2,64,W)==16
def check(pair):
    seen={1}
    work=[1]
    while work:
        x=work.pop()
        for g in (*pair,-1):
            assert gcd(g,W)==1
            y=x*g%W
            if y not in seen:
                seen.add(y)
                work.append(y)
    hits=set()
    for x in seen:
        u=16*x%W
        for _ in range(60):
            if (u-1)%W in seen:hits.add((u-1)%W)
            u=2*u%W
    return len(seen),len(hits)
lines=open('subgroup.log').read().splitlines()
assert len(lines)==28
for pair,row in zip(combinations(P,2),lines):
    label,n,h=row.rsplit(' ',2)
    assert literal_eval(label)==pair and check(pair)==(int(n),int(h))
    assert bool(int(h))==(pair[1]-pair[0]==16)
print('28 subgroups checked, 26 exclusions')
