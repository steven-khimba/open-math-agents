"""Refine the three elliptic quotient tests for the case of two odd fourth powers."""
import twists as T
from itertools import product
from math import prod
import sys
T.primes=list(map(int,sys.argv[1:]))
T.rank={}
def sieve(classes):
    rows=list(classes)
    for i in range(3):
        T.rank_bounds(T.curves(t)[i] for t in rows)
        rows=[t for t in rows if T.rank[T.curves(t)[i]]]
    return rows
def descend(a):
    if a%2==0:return
    powers=[next(d for d in (p**3,p**2,p) if a%d==0) for p in T.primes if a%p==0]
    for pattern in product(range(3),repeat=len(powers)):
        m,h,w=[prod(d for d,j in zip(powers,pattern) if i==j) for i in range(3)]
        if w%8!=5 or any(w%p==0 and p%4==3 for p in T.primes):continue
        if m==h==1 and sum(w%p==0 for p in T.primes)==1:continue
        # Order the even term first. The odd terms are m² and −W.
        u=(4*h*h,m*m,-w)
        if T.viable(u,odd_roots=True): yield u
classes=[t for t in T.classes() if T.viable(t)]
rows=sieve(classes)
print('local',len(classes),'elliptic',len(rows))
left=[t for t in rows if t[1:]!=(-1,1)]
print('other odd patterns',len(left))
pairs={a:list(descend(a)) for a,b,c in rows if (b,c)==(-1,1)}
print('fourth powers after descent + local',[(a,u) for a,u in pairs.items() if u])
for a,sub in pairs.items():
    rem=sieve(sub)
    if rem:
        print('surviving descent',a,rem)
        left.append((a,-1,1))
print('remaining least cases',len(left))
for t in left:print(t)
