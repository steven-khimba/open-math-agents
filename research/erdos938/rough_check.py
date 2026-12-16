"""Finite exact checks for the polynomial and trace identities in rough-pell.md."""
from sympy import symbols, expand, chebyshevt, sqrt, diff, Poly
from math import gcd, prod
from rays import deficient
z = symbols('z')
trace=[2,z]
for i in range(2,52):
    trace.append(expand(z*trace[-1]-trace[-2]))
    assert Poly(trace[-1],z).LC()==1
for n in range(1,52,2):
    F=expand(sqrt(2)*chebyshevt(n,z/sqrt(2)))
    assert Poly(F,z).domain.is_ZZ
    assert expand((z*z-2)*diff(F,z)**2 - n*n*(F*F-2))==0
    assert expand((z*z-2)*diff(F,z,2) + z*diff(F,z) - n*n*F)==0
    assert expand(trace[n].subs(z,2*z*z-2)-2*F*F+2)==0
    assert abs(F.coeff(z,1))==n
print('26 odd degrees through 51 passed polynomial, differential and trace checks')
# A deterministic way to obtain seeds whose indices avoid small prime factors.
# The vector of seeds below is finite and only tests the construction.
for M in [3,15,105,1155,15015]:
    first=next(t for t in range(M,31*M,2*M) if prod(deficient(t*t-2))==t*t-2)
    assert gcd(M,first*first-2)==1
    print('M',M,'seed',first,'D = index',first*first-2)
