"""Exact controls for Descent29. No primality or height assumptions."""
from math import gcd,isqrt
from sympy import divisors
cases=boundaries=traces=0
for n in range(2,603,6):
    T=(4*n-2)//3
    P=2+3*T*T
    A,x=1,1-n
    U0,U1=0,1
    V0,V1=2,P
    V=[2]
    for j in range(1,49):
        a,b=A,x
        A,x=(1+3*T*T)*a+3*T*b,T*a+b
        B,rem=divmod((n-1)*A+x,n*n)
        assert not rem and B==T*U1
        k=A-n*B
        y=k-B
        z=4*x-k
        assert A%2 and not B%2 and k*(A+3*n*B)==4*A*B+1
        assert 4*B*x==k*k-1 and 4*A*y==3*k*k+1 and 4*x*y==k*z+1
        aa,bb=3*x-n*z,(z-y)//3
        assert (z-y)%3==0 and aa==a and aa-n*(aa-n*bb)==b
        assert aa-n*bb==k-T*z and 4*y*aa==z*z+3 and 12*x*bb==z*z-1
        boundaries+=bb==0
        V.append(V1)
        if j%2==0:
            r=j//(j&-j)
            w=V[r]//2
            assert w%4==3 and B%w==0 and gcd(w,B//w)==1
            traces+=1
        assert isqrt(B)**2!=B
        U0,U1=U1,P*U1-U0
        V0,V1=V1,P*V1-V0
        cases+=1
print(cases,'reverse and descent checks,',boundaries,'boundary hits,',traces,'trace obstructions')
pairs=0
for h in range(1,50001):
    L=(4*h)**2
    for k in divisors(L+1):
        w=(L+1)//k
        if w<=k:break
        D,rem=divmod((w-k)*(w+3*k),8*L)
        assert rem or D%3!=1
        pairs+=1
print(pairs,'factor pairs for every L=(4h)^2 with 1<=h<=50000, no admissible square')
