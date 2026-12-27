"""Formal cancellation, cost arithmetic and strict margins under the cut assumptions."""
from sympy import symbols, expand, Rational
I,c,K,L,g,d=symbols('I c K L g d')
F=c+I*K
assert expand(c**2*(L*I**2-g)-F*(g*(I*K-c)+d*I**2)-I**2*(L*c**2-g*K**2-d*F))==0
print('Unnormalised double reduction passed')
s,S,j,h,r,q,b=symbols('s S j h r q b')
lead=S-s+j+b+r-q
assert expand(2*b-j-2*h-lead-(b-S-2*j-2*h+s)-(q-r))==0
assert expand((1-b)+S-(2*(1-b)-j)-(lead-1)-(s+q-r))==0
print('Surviving short placement bounds passed')
for e in [0,Rational(1,5000)]:
    w=(1-e)/2
    a=1-w
    assert 2+w-(9+a)/2 > -3+a
    assert 2*a-1==e and 2*w-e==1-2*e
    assert a+e+4*e-w==6*e
    assert 14+4+1+2+8+4==33
    assert 2*33+2+34+2==104 and 4+34+7==45
    assert 9*45+18+18*104==2295
    assert 2295*e<w and 3*w+45*e<2 and w+104*e<1+e
print('Coefficient, degree, separation and error margins passed')
