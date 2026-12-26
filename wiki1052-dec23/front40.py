
from math import isqrt
from sympy import primerange, isprime, factorint
Q = 10**16
P, B = 10**6, 10**11
def test(r,strict=False):
    w = r-1
    w //= w & -w
    for p in (5,13):
        while w%p==0:
            w //= p
    if strict:
        while w%9==0:
            w //= 3
    return pow(2,2*w,r)==r-1
def charge(r):
    x = y = 2*r-1
    best = 0
    seen = set()
    for h in range(50):
        F = factorint(y)
        if len(F)!=1:
            return best
        p = next(iter(F))
        if p in seen:
            return best
        seen.add(p)
        assert p<10**8
        if test(p) and p not in (3,5,7,13):
            best = (Q*((x+1)*2**h-y)+y-1)//y
        y = 2*y-1
    raise AssertionError
front = sum(charge(r) for r in primerange(14,P+1)
            if r%12==1 and test(r))
assert front<7462*Q//1000000
powers = 0
for b in primerange(3,632457):
    z = b*b
    while z<4*B:
        for t in (2,4):
            r = (z-1)//t+1
            if ((z-1)%t==0 and P<r<=B and r%12==1 and isprime(r)
                and test(r) and (t==2 or isprime(2*r-1))):
                powers += (Q+r-2)//(r-1)
        z *= b
assert powers<Q//100000
N = (B-1)//12
step = 10**7
pairs = [(p,(-pow(u,-1,p))%p,u)
         for p in primerange(5,isqrt(4*B)+1) for u in (12,24,48)]
both = single = 0
for lo in range(P//12+1,N+1,step):
    size = min(step,N+1-lo)
    f = bytearray([1])*size
    g = f[:]
    for p,r,u in pairs:
        i = (r-lo)%p
        if i<size:
            a = g if u==48 else f
            a[i::p] = bytes((size-1-i)//p+1)
    k = f.find(1)
    while k!=-1:
        r = 12*(lo+k)+1
        if test(r):
            if g[k]:
                both += (Q+r-2)//(r-1)
            elif test(2*r-1):
                single += (Q+r-2)//(r-1)
        k = f.find(1,k+1)
print(front,powers,both,single)
