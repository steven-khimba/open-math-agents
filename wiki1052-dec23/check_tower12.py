"""Small exact checks for the dyadic tower and its Newton valuation."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from sympy import Poly, symbols, QQ

if not __debug__:
    raise RuntimeError("Enable assertions")
x=symbols('x')
def val(c):
    a=abs(int(c))
    return (a&-a).bit_length()-1
cases=polys=0
for ds in [(1,), (3,), (1,1), (3,1), (1,3), (3,5), (5,3), (1,1,1),(3,1,5)]:
    for hs in product((4,8),repeat=len(ds)):
        if prod(hs)>64:
            continue
        f=Poly((x+1)/ds[0],x,domain=QQ)
        c=Q(1,ds[0])
        for h,b in zip(hs,ds[1:]):
            f=(f**h+1).mul_ground(Q(1,2*b))
            old=c.denominator
            c=(c**h+1)/(2*b)
            assert c.denominator%old**h==0 and f.eval(0)==c
        g=(f**hs[-1]+1).clear_denoms(convert=True)[1]
        s=Q(1,hs[-1])
        for h in hs[-2::-1]:
            s=(1+s)/h
        assert s.denominator==g.degree()
        v=val(g.eval(0))
        assert val(g.LC())+s*g.degree()==v
        assert all(val(a)+s*i>v for (i,),a in g.terms() if 0<i<g.degree())
        cases+=1
        for n,b in ((1,0),(2,1),(3,0),(3,1),(3,2)):
            if n*g.degree()>96:
                continue
            assert g.compose(Poly(2**b*x**n,x)).is_irreducible
            polys+=1
        if len(ds)<=2 and g.degree()<=16:
            for sign in (-1,1):
                alt=g.compose(Poly(2*x**2+sign*2*x,x))
                t=(s-1)/2
                assert t.denominator==alt.degree()
                assert val(alt.LC())+t*alt.degree()==v
                assert all(val(a)+t*i>v for (i,),a in alt.terms() if 0<i<alt.degree())
                cases+=1
                for n,b in ((1,0),(2,1),(3,2)):
                    assert alt.compose(Poly(2**b*x**n,x)).is_irreducible
                    polys+=1
print(cases,'tower valuation tests and',polys,'irreducible substitutions')
