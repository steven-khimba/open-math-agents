"""Exact tests of Rotation9 (2) on rational polynomial divisors."""
from math import gcd
from sympy import Poly, cyclotomic_poly, symbols, totient
if not __debug__:
    raise RuntimeError("Enable assertions")
x=symbols('x')
cases=nontrivial=sharp=0
for f in ((1+x)/2,(1+x**2)/2,1+x,1+x+x*x,1-x+x*x,2+x,1+2*x+x**3,1+x+x**4,
          1+x**2,1+x**3,1+x**4,1+x**5,1+x**6):
    d=int(Poly(f,x).degree())
    for j in (1,2,3):
        for m in (2,4,6,8,10,12,14,16,18):
            h=Poly(cyclotomic_poly(m,x).subs(x,f.subs(x,x**j)),x)
            if h.degree()>72:
                continue
            for g,_ in h.factor_list()[1]:
                rmax=gcd(*(a for (a,) in g.monoms()))
                for r in range(1,rmax+1):
                    if rmax%r or gcd(j,r)!=1:
                        continue
                    assert g.eval(0)!=0 and h.rem(g).is_zero
                    assert r<=2*d and totient(m)<=g.degree()<=2*d*(g.degree()//r)
                    cases+=1
                    nontrivial+=r>1
                    sharp+=r==2*d
print(cases,'factor tests,',nontrivial,'nontrivial rotations,',sharp,'equalities in the rotation bound')
