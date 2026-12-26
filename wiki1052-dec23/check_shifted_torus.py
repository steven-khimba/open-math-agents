"""Finite local controls, not a verification of the Vojta input."""
from fractions import Fraction
from math import gcd
from sympy import divisors
from random import Random
rng=Random(1052)
cases=negative=cancel=proper=composite=0
def strip(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return n,v
for p in (2,3,5,7,11,13):
    for D in range(2,17):
        for X in divisors(p**D+1):
            if X<3:continue
            for _ in range(15):
                h=rng.randint(1,D)
                A=rng.randint(1,20)*p**rng.randint(0,2)
                C=(A*p**h-1)//X
                if C==0: continue
                B=A*p**h-C*X
                if B>2*A*C:continue
                factor=rng.choice((1,2,3,5,7))
                A,B,C=A*factor,B*factor,C*factor
                X0=X//gcd(B,X)
                if X0<=1:continue
                a,v=strip(A,p)
                b,t=strip(B,p)
                h1=h+v-t
                if h1<=0:continue
                U=Fraction(a,b)
                i=(2*D+h1)//(2*h1)
                j=D-i*h1
                x=U**i*Fraction(p)**(-j)
                y=U*p**h1
                assert y==Fraction(A*p**h,B)
                assert x==y**i/Fraction(p**D)
                assert (y-1).numerator%X0==0
                assert (x+1).numerator%X0==0
                assert gcd(U.numerator*U.denominator*p,X0)==1
                assert 2*abs(j)<=h1
                assert X0<=2*max(U.numerator,U.denominator)**i*p**abs(j)
                cases+=1
                negative+=j<0
                cancel+=X0<X
                proper+=U.denominator!=1
                composite+=X0%4==0 or X0%9==0
print('Valid compressed inputs:',cases)
print('Negative remainder, cancellation, rational coefficient, 4 or 9 dividing retained modulus:',negative,cancel,proper,composite)
assert min(negative,cancel,proper,composite)>0

# The two rational abc identities, tested without invoking any asymptotic bound.
from sympy import primerange,n_order
rounds=0
for r in primerange(3,30):
    for q in primerange(3,50000):
        if (q+1)%r:continue
        order=int(n_order(r,q))
        if order%2:continue
        d=order//2
        m,h=strip(q+1,r)
        i,j=divmod(d,h)
        assert pow(m,i,q)==(-pow(r,j,q))%q
        assert pow(m,i+1,q)*pow(r,h-j,q)%q==q-1
        if d<=500:
            K=(m**i+r**j)//q
            U=(m**(i+1)*r**(h-j)+1)//q
            assert m**i+(K+r**j)==K*m*r**h
            assert m**(i+1)*r**(h-j)+(U+1)==U*m*r**h
        rounds+=1
print('Both rounding congruences:',rounds)
