"""Finite payment calculation. All primality and threshold checks are exact."""
from math import prod, log2
from sympy import factorint
from functools import lru_cache
if not __debug__: raise RuntimeError("Enable assertions")

def h(x):return (x+1)//((x+1)&-(x+1))

@lru_cache(None)
def certified(n):
    factors={int(q):int(k) for q,k in factorint(n).items()}
    assert n==prod(q**k for q,k in factors.items())
    for q in factors:
        assert q>=2
        if q==2:continue
        support=certified(q-1)
        for t in range(2,10000):
            if pow(t,q-1,q)==1 and all(pow(t,(q-1)//p,q)!=1 for p in support):
                break
        else:raise ValueError(q)
    return factors

@lru_cache(None)
def g(p,e):
    return prod((q if q==5 else h(q))**k for q,k in certified(h(p**e)).items() if q not in [3,7])

def cost(r):
    best=25**r
    who=None
    for e in range(80):
        m=h(3**e)*(g(3,e) if e<79 else 1)
        for f in range(45):
            n=h(7**f)*(g(7,f) if f<44 else 1)
            extra=certified(h(3**e)).get(7,0) if e<79 and f<44 else 0
            for k in range(min(e,r)+1):
                l=min(f-extra,r-k)
                if l<0:continue
                new=m*n*3**k*7**l*25**(r-k-l)
                if new<best:best=new;who=(e,f,k,l)
    print(r,best,log2(best),who)
    return best

def limits(r):
    u,v=divmod(27+r,4)
    return ((8-v)*20996011,2**(u+1))
if __name__=='__main__':
    assert sum(i+1 for i in [2,3,5,7,13,17,19,31,61,89,107,127])==493
    for r in (38,39,40):
        A,B=limits(r)
        print('required sum',r,A/B-493)
    assert cost(41)>2**175
    assert cost(11)>2**42
    assert cost(13)>2**51
    print(certified.cache_info())
    assert prod(range(3,132,2))>2**356
    assert prod(range(3,76,2))*3**40>2**236
    assert 25*2**356 < 2**361
    assert 25*2**356 < 2**236*21*9**38
    assert 24**4<2**19
    for r,upper in [(39,361+65+27),(40,236+36+27)]:
        A,B=limits(r)
        assert A>(493+upper)*B
