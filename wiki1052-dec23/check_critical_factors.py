"""Finite controls for CompositeStrip. Verify degrees and critical value powers."""
from sympy import symbols,Poly,cyclotomic_poly,divisors,totient,primefactors,prod,resultant
from math import gcd
x,y=symbols('x y')
def odd(n):
    while n%2==0:n//=2
    return n
count=0
for d in range(1,37):
    for s in range(d):
        M=odd(gcd(s,d))
        split=d%4==0 and s%4==2
        expected=sorted([int(totient(h))*d//M//(1+split) for h in divisors(M)]*(1+split))
        actual=sorted(f.degree() for f,e in Poly(1+2**s*x**d,x).factor_list()[1])
        assert actual==expected,(d,s,actual,expected)
        count+=1
tests=0
for n in range(1,46,2):
    if prod(primefactors(n))!=n:continue
    for twist in (False,True):
        b=int(totient(n))*(2 if twist else 1)
        if b>32 or b<2:continue
        if twist:
            p=Poly(cyclotomic_poly(8*n,x),x)
            # Replace x with sqrt(2)*x, splitting over Q
            p=Poly(sum(c*2**(i//2)*x**i for (i,),c in p.terms()),x)
            factors=[f for f,e in p.factor_list()[1]]
            assert len(factors)==2
        else:factors=[Poly(cyclotomic_poly(2*n,x),x)]
        for f in factors:
            assert f.degree()==b and f.nth(1)
            for j in (1,2,3,4):
                g=Poly(resultant(f.diff().as_expr(),f.as_expr()**j-y,x),y)
                assert g.degree()==b-1 and g.is_sqf and g.eval(0) and g.eval(f.nth(0)**j)
                tests+=1
print('factor degrees, critical value power tests',count,tests)
