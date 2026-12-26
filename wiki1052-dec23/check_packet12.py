"""Finite irreducibility and omitted-case controls for Packet12."""
from math import gcd
from sympy import Poly, cyclotomic_poly, symbols
if not __debug__:
    raise RuntimeError("Enable assertions")
x,t=symbols('x t')
counts=[0,0]
for m in (8,16,6,10,12,20,24):
    f=Poly(cyclotomic_poly(m,t),t)
    h=m&-m
    h//=2
    mixed=m!=2*h
    for N in range(1,9):
        for b in range(N):
            if mixed and ((gcd(b,N)&(gcd(b,N)-1)) or (h==1 and N%2==0 and b%2==0)):
                continue
            for D in (1,3,5,9):
                z=Poly(2**b*x**N+1,x)
                P=sum(c*D**(f.degree()-i)*z**i for (i,),c in f.terms())
                assert P.degree()==N*f.degree() and P.is_irreducible,(m,N,b,D)
                counts[mixed]+=1
print(counts[0],"pure and",counts[1],"mixed irreducible specialisations")
p=Poly((4*x**3+1)**2+1,x)
assert sorted(g.degree() for g,e in p.factor_list()[1])==[2,4]
print("excluded h=2 case splits in degrees 2 and 4")
