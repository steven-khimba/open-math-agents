"""Finite witness checks for the 23 family. No completeness claim for unscanned cores."""
from math import isqrt

def P(n,t):
    # For odd n, sqrt(2) T_n(t/sqrt(2)). Use the recurrence on odd indices.
    assert n%2==1 and n>0
    a,b=t,2*t**3-3*t
    for _ in range((n-1)//2):
        a,b=b,2*(t*t-1)*b-a
    return a

def first_intruder(x):
    for b in range(2,5001):
        if b==23 or any(b%(i*i)==0 for i in range(2,isqrt(b)+1)):
            continue
        a=isqrt((x*x-3)//b**3)
        if a*a*b**3>(x-2)**2:
            return b,a

for k in range(30):
    n=23*(2*k+1)
    x=P(n,5)
    assert x==P(23,P(2*k+1,5))
    assert 23**3*isqrt((x*x-2)//23**3)**2==x*x-2
    if n%7==0:
        t=P(n//7,5)
        assert P(7,t)==x
        assert (x-1)**2 < (8*t**4-16*t*t+1)**2*(t*t-1)**3 < x*x-2
    hit=first_intruder(x)
    if k==0:
        assert hit is None and x==15191131279719638885
        continue
    assert hit,(k,x)
    b,a=hit
    print(k,b,a,sep=',')
