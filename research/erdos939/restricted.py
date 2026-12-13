"""Fresh complete check for the restriction to exceptional odd primes 3,5,7."""
import sys
import twists as T
from unified import solve, getdata, rotations
from itertools import product
from math import gcd
if not __debug__: raise RuntimeError("Run without -O")
T.primes=[3,5,7]
T.rank={}
rows=list(T.classes())
# Disjoint support cross-check by independent coefficient allocation.
powers=[3**i*5**j*7**k for i,j,k in product(range(4),repeat=3)]
expected={(a<<e,b,c) for a in powers for b in [-n for n in powers] if gcd(a,b)==1
          for c in powers+[-n for n in powers] if b<=c and gcd(a*b,c)==1 for e in range(4)}
assert len(rows)==len(set(rows))==len(expected)==6128 and set(rows)==expected
rows=[t for t in rows if T.viable(t)]
print('locally retained',len(rows))
for i in range(3):
    T.rank_bounds(T.curves(t)[i] for t in rows)
    rows=[t for t in rows if T.rank[T.curves(t)[i]]>0]
    print('after rank bound',i,len(rows))
print('zero rank used',sorted(d for d in T.rank if T.rank[d]==0))
print('two odd fourth powers, descent',sum(t[1:]==(-1,1) for t in rows))
rows=[t for t in rows if t[1:]!=(-1,1)]
db=getdata({a*b*c*c for t in rows for a,b,c in rotations(t)})
missing=[]
for t in rows:
    ok=solve(t,db)
    print('result',t,ok,flush=True)
    if not ok:missing.append(t)
print('remaining',missing)
if missing:sys.exit(1)
