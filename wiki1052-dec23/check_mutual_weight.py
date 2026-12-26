"""Exact identities for MutualWeight. No test establishes an asymptotic claim."""
from sympy import symbols, cancel, primerange
from math import gcd
from fractions import Fraction as Q
D,F,U,V=symbols('D F U V')
X,Y=D*U,F*V
B,C,T=(Y+1)/D,(X+1)/F,(X+Y+1)/(D*F)
checks=[T*F-U-B,T*D-V-C,U*V+B*V+T-T*B*D]
W,R=U/D,(T+B*V)/D
H=(R**2+T**2*W)/V
checks.extend([T*B-W*V-R,T*R*D-W*V**2-R*V-T**2,
               T**2*R*F-(W*V+R)**2-T**2*W,
               H*(R*V+T**2)-R**3-H*T**2-R*T**2*W])
W,R=D/U,(T+B*V)/U
H=(R*B-T)/W
checks.extend([V+R-T*B*W,R*U-T-T*B**2*W+R*B,
               R**3*U/W-T*(W*H+T)**2+H*R**2])
assert all(cancel(z)==0 for z in checks)
assert 1/(1+Q(5,7)+Q(1,77))==Q(11,19)
print('symbolic identities',len(checks))
def powers(p,x):
    d=p
    while x%d==0:
        yield d
        d*=p
rows=[(p**i,p) for p in primerange(3,200) for i in range(1,17)]
# Orientation is unnecessary for the exact identities. Include one
# reversed example 5^5, 3^50 with 5^3 dividing 3^50+1.
rows.append((3**50,3))
n=na=nb=0
for x,p in rows:
    for y,q in rows:
        if p==q or (y+1)%p or (x+1)%q: continue
        for d in powers(p,gcd(x,y+1)):
            for f in powers(q,gcd(y,x+1)):
                n+=1
                u,v,b,c,t=x//d,y//f,(y+1)//d,(x+1)//f,(x+y+1)//(d*f)
                assert t*d*f==x+y+1
                assert (b*v+t)%gcd(d,u)==0
                if f%v==0:
                    common=gcd(d,u)
                    w,r=d*u//common**2,(t+b*v)//common
                    assert (r*r+t*t*w)%v==0
                g=gcd(x,d**3)
                assert ((x//g)*v**3+(d**3//g)*t**3)%c==0
                g=gcd(x,u**3)
                diff=(x//g)*b**3-u**3//g
                assert diff and diff%f==0
                if u>d and d*d%u==0 and f%v==0:
                    na+=1
                    w,r=u//d,(t+b*v)//d
                    assert (r**2+t*t*w)%v==0
                    h=(r**2+t*t*w)//v
                    assert (r**3+h*t*t)%w==0
                if d>u and u%(d//u)**2==0:
                    nb+=1
                    w,r=d//u,(t+b*v)//u
                    assert (r*b-t)%w==0
                    h=(r*b-t)//w
                    assert (t**3-h*r*r)%w==0
                    if t**3==h*r*r:
                        assert (2*h*t*t)%gcd(w,u//w**2)==0
assert na and nb
print('oriented mutual choices',n,'case A divisibility',na,'case B divisibility',nb)
