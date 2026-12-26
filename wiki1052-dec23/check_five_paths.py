"""Verify the obstruction for each indicated odd multiple by exact arithmetic."""
from functools import lru_cache
from math import gcd,prod
from sympy import factorint
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
@lru_cache(None)
def prime(x):
    if x==2:return True
    assert x>2 and x%2
    f=factorint(x-1)
    assert prod(p**e for p,e in f.items())==x-1
    for p in f:
        assert prime(int(p))
        assert any(pow(b,x-1,x)==1 and gcd(pow(b,(x-1)//int(p),x)-1,x)==1 for b in range(2,500))
    return True

# Each extra listed prime occurs exactly once and is 2 mod 3.
extra={8:11489,10:9161}
for d,p in extra.items():
    assert prime(p) and p%3==2 and (5**d+1)%p==0 and (5**d+1)%(p*p)
rows=Path(__file__).with_name('five_paths.txt').read_text().splitlines()
assert [int(r.split()[0]) for r in rows]==list(range(6,102,2))
for line in rows:
    d,*path=map(int,line.split())
    x=5**d
    occupied={3:2,7:13,19:37,31:61,37:73}
    if d%4==2:occupied.update({13:x,79:157,157:313,199:397,499:997})
    for i,p in enumerate(path):
        assert prime(p) and p!=5 and (x+1)%p==0
        z=x+1
        y=1
        while z%p==0:z//=p;y*=p
        if i==0:assert y==p or (p==13 and y>13)
        clash=(p in occupied and occupied[p]!=x) or (p==13 and y>13) or y%3==2
        assert clash==(i==len(path)-1),(d,p,y)
        x=y
    print(d,path,'requires multiplier divisible by',path[0] if path[0] not in (13,37) else 'IMPOSSIBLE')
print('verified paths',len(rows),'recursive primality checks',prime.cache_info().currsize)

# Upper density among even e. In each dyadic class, first remove all
# multiples of odd parts, then restore a union bound for possible lifts.
from fractions import Fraction as F
from math import lcm
saved=F()
for s in range(1,7):
    coeff={1:1}
    error=F()
    for line in rows:
        d,r,*rest=map(int,line.split())
        if d&-d!=2**s:continue
        u=d>>s
        if any(u%k==0 for k in coeff if k!=1 and coeff[k]==-1):continue
        for k,b in list(coeff.items()):
            v=lcm(k,u)
            coeff[v]=coeff.get(v,0)-b
        if r not in (13,37):error+=F(1,u*lcm(r,extra.get(d,1)))
        if u==1:break
    saved+=(1-sum(F(b,k) for k,b in coeff.items())-error)/2**s
assert saved>F(19,25)
print('fraction excluded among even exponents, rounded down',int(saved*10**6),'/ 1000000')
