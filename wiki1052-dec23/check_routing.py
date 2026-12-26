"""Finite bookkeeping and residue checks, without calling asymptotic estimates."""
from math import prod,isqrt
from collections import Counter
from sympy import factorint
if not __debug__: raise RuntimeError('Assertions required')
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def fac(x):
    d=2
    while d*d<=x:
        if x%d==0:
            while x%d==0:
                x//=d
                yield d
        d+=1
    if x>1:yield x
def odd(x):return x//(x&-x)
checks=Counter()
for r in range(3,600,2):
    if not prime(r):continue
    for s in range(9):
        k=2**s
        roots=[j for j in range(1,r) if pow(j,k,r)==r-1]
        assert len(roots)==(k if (r-1)%(2*k)==0 else 0)
        checks['root sets']+=1
        for j in roots:
            for t in (1,3,5,9):
                assert pow(j,k*t,r)==r-1
                checks['lifts']+=1
for q in range(3,60,2):
    if not prime(q):continue
    for e in range(2,15,2):
        k=e&-e
        x=q**e
        assert (x+1)%4==2
        f=factorint(odd(x+1))
        assert prod(r**v for r,v in f.items())==odd(x+1)
        for r in f:
            assert (r-1)%(2*k)==0
            checks['outputs']+=1
# A partial collection of suppliers. Build powers from their exact inputs.
for k in (2,4,8):
    for bound in (100,300,600,1200):
        S=[p for p in range(3,bound) if prime(p) and p%(2*k)!=1]
        # Force nonempty distinct classes by selecting only larger simple sources.
        S=[p for p in S if p>bound//2]
        received=Counter(q for p in S for q in fac(odd(p+1)))
        H={q:k*((e+k-1)//k) for q,e in received.items()
           if q not in S and q%(2*k)!=1}
        assert H
        G=prod((q**e+1)//2 for q,e in H.items())
        h=prod(q**e for q,e in H.items())
        paid=prod(q**received[q] for q in H)
        assert G*2**len(H)>h>=paid
        assert (prod(S)*h*G)*2**len(H)>=prod(S)*paid**2
        checks['partial networks']+=1
print(dict(checks))
