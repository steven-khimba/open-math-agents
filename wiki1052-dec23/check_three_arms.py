"""Finite controls for ThreeArms.md, independent of the two larger replays."""
from fractions import Fraction as F
from math import gcd

def log_bounds(x):
    z=(x-1)/(x+1)
    assert 0<z<1
    lo=2*sum(z**j/j for j in range(1,32,2))
    return lo,lo+2*z**33/(33*(1-z*z))

a,b=log_bounds(F(1180661,1000000))
c,d=log_bounds(F(2))
assert F(958379,10**6)<4*a/d<4*b/c<F(958380,10**6)
print("0.958379 < 4 log2(lambda) < 0.958380")
layers=0
for r in (3,5,7,11,13,17,19,23,29,31):
    for base in range(1,18):
        if base%r==0: continue
        x=2**base
        for j in range(1,5):
            if x.bit_length()*r>50000: break
            y=x**r
            layer,rem=divmod(y+1,x+1)
            assert rem==0 and layer%(r*r)!=0 and gcd(layer,x+1) in (1,r)
            assert layer>r or (base,j,r,layer)==(1,1,3,3)
            x=y
            layers+=1
print("nested layer checks",layers)
cases=0
for Q in [2,3,4,7,8,19,127]:
    for y in range(Q,2*Q):
        for j in range(33):
            z=F(j,32)
            f=lambda t,w: (t+1)/(t-w)
            assert f(y,z)-f(y+1,z)==(1+z)/((y-z)*(y+1-z))>=F(1,4*Q**2)
            z0=F(int(Q*z),Q)
            assert 0<=f(y,z)-f(y,z0)<=F(6,Q**2)
            cases+=1
print("third path spacing checks",cases)
