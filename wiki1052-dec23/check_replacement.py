"""Finite tests of the two uniform inequalities and the restrictions at 5."""
from math import isqrt,prod
from sympy import factorint
def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))
def fac(x):
    fs={int(p):int(v) for p,v in factorint(x).items()}
    assert prod(p**v for p,v in fs.items())==x
    # Certify primes using complete p-1 factorisations and order witnesses.
    assert all(cert(p) for p in fs)
    return fs
from functools import lru_cache
from math import gcd
@lru_cache(None)
def cert(p):
    if p<100000:return prime(p)
    qs=fac(p-1)
    return all(any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//q,p)-1,p)==1
                   for b in range(2,200)) for q in qs)
def R(fs):
    return sum(1 for p,v in fs.items() if p>5 and p%3==2 and v%2)
def control(w,m):
    fs=fac(m)
    y=2**(w*m)+1
    if w==2:
        lo,hi=2**m+1-2**((m+1)//2),2**m+1+2**((m+1)//2)
        assert lo*hi==y and gcd(lo,hi)==1
        zs={**fac(lo),**fac(hi)}
    else:
        zs=fac(y)
    if w==1:
        target=sum(v for p,v in fs.items() if p%3==2)
    else:
        target=2*sum(v for p,v in fs.items() if p%8 in (5,7))-fs.get(5,0)
    assert R(zs)>=target
    for p in fs:
        if w==2:
            old=fac(4**(m//p)+1)
            assert R(zs)>=R(old)
    return target
assert __debug__
for w in (1,2):
    out=[control(w,m) for m in range(1,96,2)]
    print('mode',w,'indices',len(out),'largest guaranteed count',max(out))
for B,r in [(2,11),(4,41),(4,113)]:
    d={11:5,41:5,113:7}[r]
    assert (B**d+1)%r==0 and (B**d+1)%r**2
    assert (pow(B,d*r,r**2)+1)%r**2==0
    assert (pow(B,d*r,r**3)+1)%r**3
    if r==11:control(1,d*r)
assert pow(4,205,821)==820 and pow(4,205,821**2)!=821**2-1 and prime(821)
print('Checked lifted valuations at 11, 41, 113 and replacement by 821 at 205')
def simple(d,q):
    assert prime(q) and pow(5,d,q)==q-1 and pow(5,d,q*q)!=q*q-1
for d,q in [(32,641),(128,257),(512,19457),(2048,1503233),(8192,163841),
            (16*2593,259548929),(64*769,142824833)]:
    simple(d,q)
    assert q%3==2
for d,q in [(16,2593),(64,769),(256,1655809)]:simple(d,q)
assert 2593+1==2*1297 and prime(1297) and (1297+1)%11==0
assert (769+1)%7==0 and (1655809+1)%13==0
print('Excluded v2(f) = 4,5,6,7,9,11,13 and verified the lift at 8')
