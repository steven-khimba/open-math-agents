"""Finite controls for the layer, payment and path arguments."""
from sympy import factorint, n_order, primerange
from math import prod
from collections import Counter
if not __debug__: raise RuntimeError("Assertions required")
counts=Counter()
layers={}
for p in primerange(5,160):
    if p%3!=2:continue
    j=p
    while j<=160:
        z=(2**j+1)//(2**(j//p)+1)
        assert z%3==2
        f=factorint(z)
        targets=[r for r,v in f.items() if r%3==2 and v%2]
        assert targets
        for r in targets:
            assert n_order(2,r)==2*j and r>=2*j+1
        layers[j]=min(targets)
        counts['layers']+=1
        j*=p
assert len(set(layers.values()))==len(layers)
for a in list(range(5,160,2))+[55,5*11*23,5*11*23*47,5**3*11**2]:
    f=factorint(a)
    if any(p%3==2 and p**v>160 for p,v in f.items()):continue
    P=[p for p in f if p%3==2]
    if not P:continue
    edges={j:r for j,r in layers.items() if a%j==0}
    assert len(edges)==sum(f[p] for p in P)
    ends=[r for r in edges.values() if a%r]
    assert len(ends)>=len(edges)-len(P)+1
    assert prod(P)**(2*len(ends))>=2**(len(P)**2-len(P)*len(ends))
    for j,r in edges.items():
        if a%r==0:counts['internal']+=1
        elif a<160:
            z=2**a+1; v=0
            while z%r==0:v+=1;z//=r
            assert v%2 and (r**v+1)%3==0
            counts['returns']+=1
    counts['indices']+=1
for p in primerange(7,160):
    if p%3!=1:continue
    z=(2**p+1)//3
    assert z%8==3 and z%5 in (1,3)
    f=factorint(z)
    assert any(r%8==3 and e%2 for r,e in f.items())
    if len(f)==1:assert next(iter(f))%120!=19
    counts['five tests']+=1
print(dict(counts))
for p in primerange(7,103):
    if p%3!=1:continue
    f=factorint((2**p+1)//3)
    bad=[r for r,e in f.items() if (r**e)%3==2 or
         any(s%3==2 and v%2 and s!=5 for s,v in factorint(r**e+1).items())]
    assert bad
    print(p,min(bad))
from functools import lru_cache
from math import gcd
@lru_cache(None)
def prime(x):
    if x==2:return True
    assert x>2 and x%2
    f=factorint(x-1)
    assert prod(p**e for p,e in f.items())==x-1
    for p in f:
        assert prime(p)
        assert any(pow(b,x-1,x)==1 and gcd(pow(b,(x-1)//p,x)-1,x)==1 for b in range(2,500))
    return True
def exact(x):
    f=factorint(x)
    assert prod(p**e for p,e in f.items())==x and all(prime(p) for p in f)
    return f
for p in range(7,103,6):
    if len(exact(p))!=1 or p not in exact(p):continue
    f=exact((2**p+1)//3)
    assert any(r**e%3==2 or any(s%3==2 and v%2 and s!=5 for s,v in exact(r**e+1).items()) for r,e in f.items())
print('Exact prime certificates checked through index 102')
