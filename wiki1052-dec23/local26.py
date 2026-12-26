"""Exact residue and norm checks for Local26."""
from sympy import Poly, symbols, factor_list, compose, resultant, Rational
x, y = symbols('x y')
for h in (2,4,8,16,32,64,128):
    factors = factor_list(x**h+1, x, modulus=3)[1]
    for sign in (-1,1):
        values = []
        for f,e in factors:
            assert e == 1 and Poly(f,x).degree()%2 == 0
            values.append(int(f.subs(x,sign))%3)
        assert values.count(2)%2 == 1
        print(h,sign,values)
maps = [x,(x**2+1)/2,(x**4+1)/10,(x**2-x+1)/21]
for f in maps:
    for g in maps:
        r = Poly(compose(f,g,x),x)
        d = r.degree()
        monic = (r.as_expr()-y)/r.LC()
        for j in (1,7,13):
            v = Rational(1,4*j)
            norm = resultant(monic,12*j*(x-v),x)
            assert (norm-(-12*j)**d*(r.eval(v)-y)/r.LC()).expand()==0
print("48 norm identities passed")

from math import isqrt
from sympy import divisors
for h, cap in [(2,50000),(4,500),(8,40)]:
    tested = 0
    for j in range(1,cap+1,2):
        L = (4*j)**h
        for v in divisors(L+1):
            if v > isqrt(L): break
            w = (L+1)//v
            tested += 1
            assert (w-v)*(w+3*v) % (8*L), (h,j,v)
    print("H",h,"odd J up to",cap,"factor pairs",tested,"no integral D")
