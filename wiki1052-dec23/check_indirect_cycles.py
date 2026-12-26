"""Finite arithmetic controls for IndirectSquareCycles.md."""
from fractions import Fraction as Q
from math import gcd,prod
from sympy import factorint, primerange
from functools import lru_cache
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")

@lru_cache(maxsize=500000)
def factors(x):
    return [(int(q),int(q**v)) for q,v in factorint(x+1).items() if q>2]
def walk(x,lo,hi,used,path):
    for q,X in factors(x):
        if q in used:continue
        if lo<=q<=hi and X==q:yield q,used,path
        if X>=2*lo-1:yield from walk(X,lo,hi,used|{q},path+(X,))

def shifts(z,w,path):
    rows=(z*z,)+path+(w,)
    ms=[(x+1)//y for x,y in zip(rows,rows[1:])]
    assert all(x+1==m*y and m%2==0 for x,y,m in zip(rows,rows[1:],ms))
    assert prod(ms)*(w-1)<=z*z-1 and prod(ms)*w>=z*z
    for i in range(len(ms)):
        A=sum(prod(ms[:k]) for k in range(i+1))
        C=prod(ms[i+1:])
        B=C*w-rows[i+1]
        assert 0<=B<C and (z*z+A)%(C*w-B)==0
        yield A,B,C

def check(p,q,left,right):
    for A,B,C in shifts(p,q,left):
        if B==0 and C==1:
            multiplier=(p*p+A)//q
            for D,E,F in shifts(q,p,right):
                assert ((E*E+A*F*F)**2+D*multiplier**2*F**4)%(F*p-E)==0
        for D,E,F in shifts(q,p,right):
            u,v=F*p-E,C*q-B
            M,N=E*E+F*F*A,B*B+C*C*D
            K=Q(N*u*u+M*v*v+2*N*E*u+2*M*B*v+M*N,u*v)
            assert gcd(M,N)%K.denominator==0
            delta=K*K-4*M*N
            assert delta>0
            a=(4*M*N*E+2*K*M*B)/delta
            b=(4*M*N*B+2*K*N*E)/delta
            U,V=u-a,v-b
            assert (2*N*U-K*V)**2-delta*V*V==-4*N*(M*N+N*E*a+M*B*b)

found=Counter()
for p in primerange(3,30001):
    for q,P,left in walk(p*p,p+1,p*p,{p},()):
        for _,R,right in walk(q*q,p,p,{q},()):
            if P&R:continue
            check(p,q,left,right)
            print(p,q,left,right)
            found[len(left),len(right)]+=1
assert found=={(0,0):2,(0,2):1,(2,1):1,(0,1):1}
print('path counts by intermediate lengths',dict(found))
for d in range(3,17):
    count=Counter(x*x%(1<<d) for x in range(1,1<<d,2))
    assert max(count.values())==4
rho=Q(100,139)
assert rho/(1-rho**4)<1
assert Q(139,100)**1000 < 2**477
assert Q(1,100)+Q(2001,1000)*Q(477,1000)<Q(97,100)
assert Q(1002,1000)-Q(9,1000)*(1-Q(477,1000))<Q(999,1000)
assert {(x,t,y) for x in (1,2,3) for y in (1,2,3) for t in (1,3)
        if (x+1-2**t*y)%5==0}=={(1,1,1),(3,1,2),(2,3,1),(3,3,3)}
print('binary transitions, exponent bounds and square-root checks passed')
