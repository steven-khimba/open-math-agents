from sympy import factorint, n_order
from fractions import Fraction as F
from math import log
limit=0
def options(x,q):
    global limit
    y=x
    seen=set()
    for j in range(50):
        assert y<2**64
        fac=factorint(y)
        if len(fac)!=1:return
        p,e=next(iter(fac.items()))
        if p in seen:return
        seen.add(p)
        limit=max(limit,p)
        if p==q or p%16==1 and n_order(2,p)%8==0:
            yield frozenset(seen),e if p==q else 1000,F((x+1)*2**j,y)
        y=2*y-1
    raise AssertionError
def best(rows,seen=frozenset(),copies=0,cap=1000):
    if copies>cap:return F(0)
    if not rows:return F(1)
    k,opts=rows[-1]
    rest=rows[:-1]
    val=best(rest,seen,copies,cap)
    for primes,e,r in opts:
        if seen.isdisjoint(primes):
            val=max(val,r*best(rest,seen|primes,copies+k,min(cap,e)))
    return val
for q in (3,5,7,11,13):
    rows=[]
    for k in range(8):
        for t in range(1,14):
            x=2**t*q**k-1
            if x<3:continue
            if x>=8192:continue
            opts=list(options(x,q))
            if opts:rows.append((k,opts))
    m=best(rows)
    print(q,len(rows),m,log(m))
    assert m<=F(4096,2410)

print('largest end base checked',limit)
assert limit<200000
assert 2048/1205<1.701
