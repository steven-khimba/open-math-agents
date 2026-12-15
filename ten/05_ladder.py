from math import gcd
from fractions import Fraction
from sympy import factorint
for a in range(2,1024,4):
    t=2**a
    x=(8*t+3)//5
    y=2*x-1
    assert Fraction((x+1)*(y+1),x*y)==Fraction(16*(t+1),16*t+1)
    assert gcd(x,y)==1
    if a%12==2:assert x%7==y%13==0
    if a<=26:print(a, x, factorint(x),y,factorint(y))
for a in range(1,151):
    for b in range(a+1,151):
        u,v=2**a+1,2**b+1
        assert (v%u==0)==(b%a==0 and b//a%2==1)
        for c in range(b+1,151):
            w=2**c+1
            if gcd(w//gcd(w,v),u)==1:
                assert w%u or v%u==0
print('divisibility and non-return controls passed')
