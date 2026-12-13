"""Exact certificates for the odd-square family. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

def factors(x):
    p=2
    while p*p<=x:
        if x%p==0:
            yield p
            while x%p==0:x//=p
        p+=1
    if x>1:yield x

@lru_cache(None)
def prime(q):
    if q==2:return True
    assert q>2 and q%2
    # Lucas' criterion, recursively certifying every prime divisor of q-1.
    fs=list(factors(q-1))
    assert all(prime(p) for p in fs)
    for a in range(2,200):
        if pow(a,q-1,q)==1 and all(gcd(pow(a,(q-1)//p,q)-1,q)==1 for p in fs):
            return True
    raise AssertionError(q)

def add(d,P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and y==-v:return None
    s=(3*x*x+d)/(2*y) if x==u else (y-v)/(x-u)
    z=s*s-x-u
    return z,s*(x-z)-y

@lru_cache(None)
def point(d,n):
    if n==1:return (F(-1),F(1)) if d==-2 else (F(1),F(3))
    P=point(d,n//2)
    R=add(d,P,P)
    if n%2:R=add(d,R,point(d,1))
    x,y=R
    assert y*y==x**3+d*x
    return R

def height(d,n):
    x=point(d,n)[0]
    return max(abs(x.numerator),x.denominator)

def check(d,chains,digits):
    for k,chain in enumerate(chains,1):
        m=2**k
        for q in chain:
            assert prime(q)
            x,y=point(d,m)
            assert x.numerator%q and x.denominator%q and y.denominator%q
            assert y.numerator%q==0 and y.numerator%(q*q)
            print('curve',d,'index',m,'forces factor',q)
            m*=q
        assert m>=2**(len(chains)+1)
    lower=2**(len(chains)+1)
    assert point(d,2)[0].denominator%8==4
    assert height(d,2)<=49 and 49**3*81 < (4**3//2)**9
    # 3 log c >= 2[(m/8)^2 log(H(8G)^3/2) - log 81].
    h=height(d,8)
    r=2*(lower//8)**2
    assert h**(3*r)>2**r*81**2*10**(3*digits)
    print('curve',d,'index >=',lower,'H(8G)',h,'c > 10^',digits)

if __name__=='__main__':
    check(-2,[[7,3137],[257],[2113],[127],[15359],[379903],[525313],[8191]],137119)
    check(8,[[113,14449],[2593],[8582293451372929],[107137],[2624513],[270201830074369],[36566172673],[142626817]],274177)
