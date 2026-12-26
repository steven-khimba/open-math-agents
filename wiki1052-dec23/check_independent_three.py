"""Verify seven disjoint finite sets of forcing implications for e = 6 mod 12."""
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
from sympy import factorint
try:
    from gmpy2 import powmod as modpow
except ImportError:
    modpow=pow
assert __debug__
core={5,19,37,73}
def lucas(p,qs):
    assert p>2 and p%2 and prod(qs)==p-1
    for q in set(qs):
        assert any(modpow(b,p-1,p)==1 and gcd(modpow(b,(p-1)//q,p)-1,p)==1
                   for b in range(2,150))

@lru_cache(None)
def prime(p):
    if p==2:return True
    assert p>2 and p%2
    parts=[int(r) for r,e in factorint(p-1).items() for _ in range(e)]
    assert all(prime(q) for q in parts)
    lucas(p,parts)
    return True

def simple(x,r):
    assert prime(r) and (x+1)%r==0 and (x+1)%(r*r)!=0

def first(d,p):
    assert modpow(3,2*d,p)==p-1 and modpow(3,2*d,p*p)!=p*p-1

def chain(x,path):
    for r in path:
        assert r>3
        simple(x,r)
        x=r
    if x==73:return  # 73 already receives from 3
    if x==37:
        simple(x,19)
        x=19
    assert (x+1)%5==0

assert all(prime(p) for p in core)
first(3,73)
assert (3**2+1)%5==0
for k in (1,2,3):chain(73**k,[37] if k%2 else [])
roots={293:(73,[7]),21317:(73**2,[19]),1556069:(73**3,[]),
       1753:(3*73,[877,439]),756249049:(3*73**3,[]),
       65298837553:(3*73**3,[16300259]),
       141371889937:(3*73**3,[530743,66343,8293,29])}
sets={}
pools={}
for r,(d,path) in roots.items():
    assert prime(r) and 3*73**3%d==0
    first(d,r)
    if r==293:
        assert path==[7] and prime(7) and r+1==6*7**2 and (7**2+1)%5==0
    else:chain(r,path)
    sets[r]=({r}|set(path))-core
    pools[r]=[3,73,r]

for line in Path('independent_three.txt').read_text().splitlines():
    r,h,idx,*tail=line.split()
    r,h=int(r),int(h)
    path=list(map(int,tail))
    pool=pools[r]
    ii=list(map(int,idx.split(',')))
    assert all(0<=i<len(pool) for i in ii)
    assert all(ii.count(i)<=(3 if i==1 else 1) for i in set(ii))
    parts=[pool[i] for i in ii]
    d=prod(parts)
    assert 1<=h<=12000
    p=4*d*h+1
    assert p not in pool and p not in core
    small=[int(q) for q,v in factorint(4*h).items() for _ in range(v)]
    assert all(prime(q) for q in small)
    lucas(p,parts+small)
    first(d,p)
    chain(p,path)
    pool.append(p)
    sets[r].update(({p}|set(path))-core)

used=set(core)
for r,S in sets.items():
    assert S.isdisjoint(used) and min(S)>3
    used.update(S)
    values=pools[r][2:]
    assert len(set(values))==len(values)==1210
    print(r,'tested',len(S),'largest bits',max(S).bit_length(),'reserved bits',prod(values[-10:]).bit_length())
    assert prod(values[-10:])>2**640
assert len(used)==8583 and max(used)<2**608
print('total distinct primes including core',len(used))
for g in range(1,8):
    k=1200*g
    assert 2**k>2**(k-1)+1+2*k+4*2**(2*(k//2-2))
    assert 640*g>k//2
    print("groups",g,"layers exponent",k,"double exponential index",k//2-40)
