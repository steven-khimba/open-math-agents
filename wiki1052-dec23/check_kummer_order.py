"""Finite residue checks independent of local reciprocity, using trial primality."""
from collections import Counter
from math import prod
from sympy import factorint
if not __debug__:raise RuntimeError('Assertions required')
stats=Counter()
def prime(p):
    return p>=3 and p%2 and all(p%d for d in range(3,int(p**0.5)+2,2))
def symbol(x,m):
    n=2**m
    v=(x**(n//2)+1)//2
    factors=factorint(v)
    assert prod(p**e for p,e in factors.items())==v
    total=0
    best=0
    for p,e in factors.items():
        assert prime(p) and (p-1)%n==0
        assert pow(x,n//2,p)==p-1
        val=pow(-2,(p-1)//n,p)
        j=next(k for k in range(n) if pow(x,k,p)==val)
        total+=j*e
        ord2=0
        while val!=1:
            val=val*val%p
            ord2+=1
        best=max(best,ord2)
        stats['prime incidences']+=1
    total%=n
    if x%16 in (1,15):assert total==0
    elif x%16 in (7,9):
        assert total==n//2 and best>=1
        stats['sign']+=1
    else:
        assert 2*total%n==n//2 and best>=2
        stats['fourth root']+=1
    stats['inputs']+=1
    return total
for m in range(2,7):
    for x in range(1,10001,2):
        if x**(2**(m-1))>2**37:break
        symbol(x,m)
# At the prime over 17 the quadratic step in the cyclotomic tower
# preserves the product. With residue degree f, the number of primes
# is 2^(m-2)/f. Compute the local values and their product as exponents.
for m in range(2,16):
    f=2**max(m-4,0)
    assert pow(17,f,2**m)==1
    if f>1:assert pow(17,f//2,2**m)!=1
    # Relative to i=4 mod 17, -2 is a primitive eighth root, (-2)^2=i.
    k=(17**f-1)//2**m
    orbits=set()
    exp=0
    for t in range(1,2**m,4):
        if t in orbits:continue
        v=t
        for _ in range(f):
            orbits.add(v)
            v=v*17%2**m
        exp+=k*t
    assert exp%8==4
    stats['tower levels']+=1
print(dict(stats))
