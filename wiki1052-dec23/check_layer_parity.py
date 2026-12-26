"""Recompute signed increments directly and check modular exclusion certificates."""
from sympy import factorint, divisors, mobius
from collections import Counter
from math import gcd, prod
from functools import lru_cache
from pathlib import Path
assert __debug__
counts = Counter()
for x in range(2,81):
    vals={}
    for d in range(1, max(10,110//x.bit_length())+1, 2):
        f=factorint(x**d+1)
        vals[d]=sum(r%3==2 and r!=2 and e%2 for r,e in f.items())
        delta=sum(int(mobius(d//j))*vals[j] for j in divisors(d))
        pf=factorint(d)
        req=int(x%3==2 and len(pf)==1 and next(iter(pf))%3==2)
        exc=req and (x+1)%next(iter(pf))==0
        assert delta>=req-2*exc
        assert d==1 or delta%2==req
        counts['layers']+=1
        counts['negative']+=int(delta<0)
        counts['strict']+=int(delta>req)
        if x==2:counts['binary']+=1
# Full factorisations at deeper layers are unnecessary for checking a lift.
for x,d,r in [(2,55,11),(4,5,5),(10,11,11)]:
    assert (x**d+1)%r==0 and d%r==0 and r%3==2
    assert (x**d+1)%(r*r)==0
    print('lift',x,d,r)
assert counts['negative'] and counts['strict']
print(dict(counts))

@lru_cache(None)
def prime(x):
    if x==2:return True
    assert x>2 and x%2
    if x<10**9:
        from math import isqrt
        assert all(x%i for i in range(3,isqrt(x)+1,2))
        return True
    f=factorint(x-1)
    assert prod(p**e for p,e in f.items())==x-1
    for p in f:
        assert prime(p)
        assert any(pow(b,x-1,x)==1 and gcd(pow(b,(x-1)//p,x)-1,x)==1 for b in range(2,500))
    return True

def simple(d,q):
    assert prime(q) and pow(2,d,q)==q-1 and pow(2,d,q*q)!=q*q-1

direct={}
for line in Path('parity_primes.txt').read_text().splitlines():
    p,r=map(int,line.split())
    assert prime(p) and p%3==1 and r%3==2 and p not in direct
    simple(p,r)
    direct[p]=r
print('direct exclusions',len(direct))
indirect = [(19,174763,43691,15652822859),
            (109,2077756847362348863128179,17,1005098252856757363747351565819),
            (139,4506937,17,28817355179),
            (157,2350291,83939,37604657)]
for p,q,s,r in indirect:
    assert prime(p) and prime(s) and s>5 and s%3==2 and r%3==2
    simple(p,q)
    assert (q+1)%s==0 and (q+1)%(s*s)!=0
    simple(p*q,r)
    assert p not in direct
print('indirect exclusions', [row[0] for row in indirect])
