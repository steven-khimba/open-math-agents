"""Enumerate active constraint sets from the explicit inequalities."""
from check_five_inputs import setup,clip
from math import gcd
from itertools import combinations,product
from functools import lru_cache
@lru_cache(None)
def minors(rows):
    if not rows:return (1,)
    v=rows[-1]
    return tuple((-1)**i*sum(a*b for a,b in zip(minors_small(rows[:-1],i),v[:i]+v[i+1:])) for i in range(len(v)))
def minors_small(rows,i):
    return minors(tuple(v[:i]+v[i+1:] for v in rows))
def independent(rows,n):
    out=set()
    for chosen in combinations(rows,n):
        v=minors(chosen)
        if not v[-1]:continue
        g=gcd(*v)*(1 if v[-1]>0 else -1)
        v=tuple(i//g for i in v)
        if all(sum(a*b for a,b in zip(v,row))<=0 for row in rows):out.add(v)
    return out
for n in [3,5]:
    if n==5:
        base=[(-1,1,0,0,0,0),(0,-1,1,0,0,0),(0,0,-1,1,0,0),(0,0,0,-1,1,0),
              (0,0,0,0,-1,0),(2,1,0,0,0,-1),(1,2,0,0,0,-1),
              (1,1,2,0,0,-1),(1,1,1,2,0,-1),(1,1,1,1,2,-1)]
        choices=product([(1,1,2,1,0,-1),(2,3,2,1,0,-2)],[(1,1,1,2,1,-1),(2,2,3,2,1,-2)])
    else:
        base=[(-5,0,0,2),(-1,1,0,0),(0,-1,1,0),(0,0,-1,0),(2,0,0,-1),(1,2,0,-1),(1,1,2,-1)]
        choices=[((1,2,1,-1),),((3,2,1,-2),)]
    count=0
    for extra,poly in zip(choices,setup(n,n==3),strict=True):
        for k in range(25):
            rows=base+list(extra)
            P=poly
            if k:
                rows.append((1,)*(n-1)+(k+2,-1))
                P=clip(P,rows[-1])
            if k<24:
                rows.append((-1,)*(n-1)+(-k-3,1))
                P=clip(P,rows[-1])
            direct=independent(rows,n)
            assert direct==set(P),(n,extra,k,direct^set(P))
            count+=len(direct)
    print(n,count,'vertex occurrences matched')
