"""Symbolic identities under the physical and height hypotheses of Double105."""
from sympy import symbols, expand, diff, Rational
A,c,K,d,delta,I,I0,I1,L,g=symbols('A c K d delta I I0 I1 L g')
F=c+I*K
assert expand((L*I**2-g)*K**2-(L*c**2-g*K**2)-L*F*(F-2*c))==0
bracket=d*(F-2*c)+delta*I**2
assert expand((d*K**2+delta*F)*I**2-d*c**2-F*bracket)==0
assert expand(bracket.subs(I,I0+I1*A)-(d*(I0*K-c)+delta*I0**2)-I1*A*(d*K+delta*(2*I0+I1*A)))==0
print('First reduction, product cancellation and second residue passed')
p,z=symbols('p z')
assert expand(p**9-z**9-(p-z)*sum(p**k*z**(8-k) for k in range(9)))==0
assert diff(p**9,p).subs(p,z)==9*z**8
assert 4*9==2*18 and 4<18
assert 18-2*(8+Rational(1,2))==1
print('Ninth-power root multiplicity and merge heights passed')
