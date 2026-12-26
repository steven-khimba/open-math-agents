"""Finite tests of arithmetic steps, with no asymptotic inference."""
from math import isqrt, prod
from collections import Counter, defaultdict
from sympy import primerange, n_order, factorint
if not __debug__:
    raise RuntimeError("Enable assertions")
counts=Counter()
data=defaultdict(list)
for q in primerange(3,180):
    for k in (2,4,8,16):
        if (q**k).bit_length()>90: continue
        x=(q**k+1)//2
        factors=factorint(x)
        assert prod(int(z)**v for z,v in factors.items())==x
        assert min((z-1)&(1-z) for z in factors)<=((x-1)&(1-x))
        counts['odd parts']+=1
        for z,v in factors.items():
            assert n_order(q,z)==2*k and (z-1)%(2*k)==0
            assert pow(q,k*z,z**(v+1))==z**(v+1)-1
            assert pow(q,k*z,z**(v+2))!=z**(v+2)-1
            counts['orders and lifts']+=1
            for p,f in data[k,z]:
                m=int(z)**min(v,f)
                a=isqrt(2*k)
                prods={q**i*p**j for i in range(a+1) for j in range(a+1)}
                assert len(prods)>2*k
                assert all(pow(u,2*k,m)==1 for u in prods)
                assert len({u%m for u in prods})<=2*k and max(prods)>=m
                counts['collisions']+=1
            data[k,z].append((q,v))
for t in primerange(2,60):
    for h in range(t):
        num=den=1
        for j in range(h+1):
            x=1+(2**t-2)*2**j
            num*=x+1
            den*=x
        assert num*(2**(t+h)-(2**(h+1)-1))==den*2**(t+h)
        counts['chain identities']+=1
print(dict(counts))
