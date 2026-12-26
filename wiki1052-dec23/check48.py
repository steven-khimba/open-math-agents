"""Exact controls for TwoPaths48, including nonsquarefree fixed parts."""
from math import gcd,prod
from fractions import Fraction
from sympy import divisors, mobius, totient, cyclotomic_poly, Symbol, factorint
X=Symbol('X')
def F(t,s):
    return 2**t+1+s*(1 if t%8 in (1,7) else -1)*2**((t+1)//2)
def v2(n):
    return (n & -n).bit_length()-1
cases=degrees=0
for M in range(1,62,2):
    poly=cyclotomic_poly(4*M,X,polys=True)
    b=M//prod(factorint(M))
    for l in (7,11,13,17,25,27,35,49,77,121):
        if gcd(l,M)>1: continue
        signs=[]
        for s in (-1,1):
            C=prod(Fraction(F(e*l,s))**int(mobius(M//e)) for e in divisors(M))
            assert C.denominator==1
            C=int(C)
            assert v2(C-1)==(1+b*l)//2
            assert F(M*l,s)%C==0
            signs.append(C)
        p,q=signs
        assert p*q==poly.eval(2**l) and gcd(p,q)==1
        assert (p-1)%(q-1) and (q-1)%(p-1)
        cases+=1
    if M<16:
        for N in (2,4,6,8,10):
            for r in range(1,N,2):
                if gcd(r,N)>1: continue
                from sympy import Poly
                sides=[]
                for sign in (-1,1):
                    num=den=Poly(1,X)
                    for e in divisors(M):
                        chi=1 if (r*e)%8 in (1,7) else -1
                        term=Poly(1+2**(r*e)*X**(N*e)+sign*chi*2**((r*e+1)//2)*X**(N*e//2),X)
                        if mobius(M//e)==1: num*=term
                        if mobius(M//e)==-1: den*=term
                    side=num.exquo(den)
                    assert side.degree()==N*totient(M)
                    sides.append(side)
                assert sides[0]*sides[1]==poly.compose(Poly(2**r*X**N,X))
                degrees+=1
print(cases,'signed product, valuation and divisibility checks passed')
print(degrees,'exact polynomial degree splits passed')
