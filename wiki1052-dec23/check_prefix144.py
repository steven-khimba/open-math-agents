"""Finite arithmetic controls. No synthetic list is asserted unitary perfect."""
from fractions import Fraction as F
from collections import Counter
from math import prod
from random import Random
from sympy import factorint, primerange
rng=Random(1052)
checks=Counter()
for p in (3,5,7,11,13,17,19,23,29,31):
    for b in range(1,17):
        if b%p==0: continue
        for j in range(2,5):
            n=b*p**(j-1)
            top=pow(2,p*n,p*p)+1
            base=pow(2,n,p*p)+1
            f=sum((-pow(2,n,p*p))**i for i in range(p))%(p*p)
            assert f*base%(p*p)==top%(p*p)
            assert (f%p==0)==((2**b+1)%p==0)
            assert f!=0
            checks['loss' if f%p==0 else 'no loss']+=1
# Deleting successive leaves cancels every h and leaves their prime product.
for _ in range(250):
    leaves=sorted(rng.sample(list(primerange(5,5000)),rng.randrange(1,18)))
    hs=[(q+1)//((q+1)&-(q+1)) for q in leaves]
    U=prod(hs)*rng.choice((1,3,7,9,15))
    ratio=F(U)
    for i,(q,h) in enumerate(zip(leaves,hs),1):
        U=U//h*q
        ratio*=F(q,q+1)
        assert U%prod(leaves[:i])==0
        assert F(U,ratio).denominator==1 and (int(U/ratio)).bit_count()==1
        checks['deletion']+=1
# Maximal growth recurrence and integrated prefix counts, using integer cutoffs.
for L in range(16,161):
    starts=5*L
    xs=[starts]
    for j in range(L+2):
        xs.append(starts+sum(xs))
    assert all(x==starts*2**i for i,x in enumerate(xs))
    for k in range(L):
        count=sum(x<2**k for x in xs)
        assert starts+sum(x for x in xs if x<2**k)>=2**k
        assert starts*2**count>=2**k
        checks['doubling']+=1
    assert sum(max(0,L-x.bit_length()+1) for x in xs)==sum(sum(x<2**k for x in xs) for k in range(L+1))
    checks['layer sum']+=1
for d in range(32,400):
    assert sum(range(32,d+1))*2==d*(d+1)-31*32
    assert sum(i*(i+1) for i in range(d+1))*3==d*(d+1)*(d+2)
    checks['quadratic sum']+=1
print(dict(checks))
