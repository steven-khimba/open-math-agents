"""Finite arithmetic checks only. The asymptotic thresholds are not tested."""
from collections import Counter
from functools import lru_cache
from math import prod
from sympy import divisors, factorint, n_order, totient

if not __debug__: raise RuntimeError("Enable assertions")
stats = Counter()

def odd(a):
    return a // (a & -a)

@lru_cache(None)
def D(a):
    return 1 if odd(a)==1 else int(n_order(2,odd(a)))

# Recover cyclotomic values independently by exact division.
phi2 = {}
for k in range(1,201):
    phi2[k],rem = divmod(2**k-1, prod(phi2[j] for j in divisors(k) if j<k))
    assert not rem
    if k%2: continue
    d=k//2
    assert (2**d+1)%phi2[k]==0
    assert 2**int(totient(k)) < 4*phi2[k] < 16*2**int(totient(k))
    old=1
    for p,v in factorint(phi2[k]).items():
        order=int(n_order(2,p))
        if order!=k:
            assert v==1 and p==max(factorint(k))
            assert k%order==0 and set(factorint(k//order))=={p}
            old*=p
            stats['imprimitive occurrences']+=1
        else:
            assert pow(2,d,p**v)==p**v-1
            stats['primitive occurrences']+=1
    assert old<=k
    assert phi2[k]>old or k==6
    stats['even indices']+=1

for a in range(1,2501):
    ds=[d for d in divisors(a) if (a//d)%2]
    assert len(ds)==len(divisors(odd(a)))
    if a<=100: assert prod(phi2[2*d] for d in ds)==2**a+1
    for d in ds:
        assert D(a)%D(d)==0 and d*D(a)<=a*D(d)
        stats['order lifts']+=1

# Test the residue restriction without requiring primality of the top.
for m in range(1,401):
    for word in [(), (1,), (2,), (1,3,1), (2,1,1,1), (1,)*9, (5,4,3,2,1)]:
        C=1
        for g in word: C=(C<<g)+1
        cost=sum(word)
        hits=[t for t in range(2,301) if (pow(2,t+cost,2*m)-C-1)%(2*m)==0]
        if hits:
            assert m & -m <= 2**cost
            assert len({t%D(m) for t in hits})==1
            assert len(hits)<=1+298//D(m)
            stats['residue groups with hits']+=1
            stats['nontrivial spacings']+=len(hits)-1
print(dict(stats))
