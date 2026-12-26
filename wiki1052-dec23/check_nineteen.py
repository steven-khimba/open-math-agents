from functools import lru_cache
from math import gcd,prod
from pathlib import Path
from sympy import factorint
try:
    from gmpy2 import powmod as modpow
except ImportError:
    modpow=pow
assert __debug__
required={73,19}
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


def clash(x,left,right=()):
    parents=[]
    for path in (left,right):
        if not path:
            assert left[-1]==19 and pow(2,9,19)==18
            parents.append(2)
            continue
        y=x
        for p in path[:-1]:
            assert p>5
            required.add(p)
            simple(y,p)
            y=p
        q=path[-1]
        assert q==left[-1] and q>5 and prime(q) and (y+1)%q==0
        required.add(q)
        parents.append(73 if y==x and x%73==0 else y)
    assert parents[0]!=parents[1]

simple(3**6,73)
for k in range(1,32):
    x=73**k
    if k%2: clash(x,[37,19])
    elif k==26: clash(x,[41,7],[2874427152725308160868853057,218227,613,307,7])
    elif k%4: clash(x,[13,7],[41,7])
    elif k%8: clash(x,[14199121,7],[14199121,144889,14489,7])
    elif k%16: clash(x,[17],[25057,17])
    else:
        big=325188939908904785521061417281
        clash(x,[big,7],[big,1110085633,7])

from ast import literal_eval
pool=[]
def add(d,p):
    assert p>73 and p not in pool
    first(d,p)
    required.add(p)
    pool.append(p)

for line in Path(__file__).with_name('nineteen_paths.txt').read_text().splitlines():
    d,h,paths=line.split(' ',2)
    d,h=int(d),int(h)
    left,right=literal_eval(paths.replace('] [','],['))
    p=left[0]
    assert d>0 and (3*73**31)%d==0 and p==4*d*h+1 and prime(p)
    assert not right or right[0]==p
    clash(p,left[1:],right[1:])
    add(d,p)
assert len(pool)==8
for line in Path(__file__).with_name('nineteen_forcing.txt').read_text().splitlines():
    t,j,h,*indices=map(int,line.split())
    assert t in (1,3) and 0<=j<=31 and 1<=h<=760
    assert len(set(indices))==len(indices) and all(0<=i<len(pool) for i in indices)
    factors=[73]*j+[pool[i] for i in indices]+([3] if t==3 else [])
    d=prod(factors)
    p=4*d*h+1
    assert p%19==18
    small=[int(q) for q,v in factorint(4*h).items() for _ in range(v)]
    assert all(prime(q) for q in small)
    lucas(p,factors+small)
    add(d,p)
assert len(pool)==1210 and prod(pool[1200:])>2**640
print('Forced primes',len(pool),'required unsplit',len(required),'minimum',min(required))
print('Reserved product bit length',prod(pool[1200:]).bit_length())
