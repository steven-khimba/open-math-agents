"""Finite integer and path checks, independent of entropy assumptions."""
from random import Random
from fractions import Fraction
from math import prod
rng=Random(105264)
def odd():
    return 2*rng.randint(1,10)+1

# Exterior path with odd input multipliers and exact row successors.
for test in range(1000):
    z=odd()
    d=z
    M=I=1
    B=0
    for _ in range(rng.randint(1,10)):
        x=odd()
        c=2
        while (x*d+1)%(2*c)==0:
            c*=2
        d=(x*d+1)//c
        B=x*B+M
        I*=x
        M*=c
    r=d
    assert I*z+B==M*r
    W=r*odd()
    V=2*z*(W//(2*z)+1)
    T=V-W
    Vp=V*M//z
    Wp=W*I//r
    Tp=Vp-Wp
    assert min(T,Tp)>0 and T*Tp%2
    assert Tp*r==I*T+V//z*B
    assert Tp*z==M*T+W//r*B

# Algebraic split systems with a free positive common-path offset N.
for test in range(1000):
    p=rng.choice([3,5,7,11,13])
    r=p**rng.randint(1,4)
    D=r*p**rng.randint(0,6)
    a,m,l,C=[2*rng.randint(1,15) for _ in range(4)]
    P,I,Q=[odd() for _ in range(3)]
    y,z=odd(),odd()
    while P*y>=a*D or I*z>=m*r or l*(C*y*z-1)<=Q*D*r:
        a*=2
        m*=2
        C*=2
    R=a*D-P*y
    S=m*r-I*z
    Z=C*y*z-1
    N=l*Z-Q*D*r
    T=l*C*a*z-P*Q*r
    Tp=l*C*a*m-P*Q*I
    lam=Fraction(D,r*r)
    J=T*I*lam*r-l*C*m*R
    assert min(T,Tp)>0 and T*Tp%2
    assert Tp*r==I*T+l*C*a*S
    assert T*D==l*C*z*R+P*(N+l)
    assert r*J==I*P*(N+l)-l*C*S*R
    assert Tp*J-I*I*T*T*lam==l*C*(T*I*lam*a*S-Tp*m*R)
print('1000 exact path systems and 1000 algebraic split systems verified')
