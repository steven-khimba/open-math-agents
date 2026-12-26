"""Finite tests for quadratic starts, affine extensions and trace recurrence."""
from sympy import Poly, symbols, QQ
from math import isqrt
from fractions import Fraction
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")
x=symbols('x')
def val(a):
    n=abs(int(a))
    return (n & -n).bit_length()-1
cases=polys=0
for ds,hs in [((d,),(h,)) for d in (1,3,5,9) for h in (4,8,16)]+[
    ((d,e),(4,4)) for d,e in product((1,3,5),repeat=2)]:
    f=Poly(x/ds[0],x,domain=QQ)
    t=Fraction(1,hs[-1])
    for h,b in zip(hs,ds[1:]):
        f=(f**h+1).mul_ground(Fraction(1,2*b))
        t=(1+t)/h
    g=(f**hs[-1]+1).clear_denoms(convert=True)[1]
    P=g.compose(Poly(x*x-x+1,x))
    assert t.denominator==P.degree()//2
    v=val(P.eval(0))
    assert all(val(c)+j*t>=v for (j,),c in P.terms())
    assert val(P.nth(t.denominator))==0
    q=Fraction(f.eval(QQ(3,4)))
    norm=q.numerator**hs[-1]+q.denominator**hs[-1]
    assert isqrt(norm)**2!=norm
    cases+=1
    for N,b in ((1,0),(2,0),(2,1),(3,1),(3,2),(4,3)):
        if P.degree()*N<=96:
            assert P.compose(Poly(2**b*x**N,x)).is_irreducible
            polys+=1
print(cases,'norm and valuation tests,',polys,'quadratic tower substitutions')
odd=0
for C in range(2,42,2):
    for N in range(1,10):
        for b in range(N):
            if N%2==0 and b%2==0:
                continue
            assert Poly((2**b*x**N)**2-2**b*x**N+C,x).is_irreducible
            odd+=1
assert not Poly(x**4-x*x+16,x).is_irreducible
a,b=2,1
for j in range(2,1001):
    a,b=b,b-2*a
    if j>=3:
        assert b%8==(3 if j%2 else 1)
print(odd,'trace-one substitutions, parity counterexample and traces through index 1000')

joins=0
for C,B in ((2,2),(4,12),(6,30),(10,22),(8,40)):
    for h in (4,8):
        f=Poly(x*x-x+C,x)
        for g in (f**h+B**h,(f**h+B**h)**4+(2*B**h)**4):
            for N,b in ((1,0),(2,1),(3,2)):
                if g.degree()*N<=96:
                    assert g.compose(Poly(2**b*x**N,x)).is_irreducible
                    joins+=1
print(joins,'even-denominator tower substitutions')
