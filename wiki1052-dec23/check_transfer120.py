"""Symbolic transfer identity and removal of the short extra factor."""
from sympy import symbols, cancel
t,T,K,Q,I,X,Ys,Y0,Z0,H,A,a,m,S=symbols('t T K Q I X Ys Y0 Z0 H A a m S')
Hs=Q*I**2*(K+T*Ys)/X+t**2*Ys
Zs=t*X/(Q*I**2)
D=(H-t**2*Y0)*Z0-t*(K+T*Y0)
assert cancel(D-(t**2*Z0+t*T)*(Ys-Y0)+(Hs-H)*Z0+(Hs-t**2*Ys)*(Zs-Z0))==0
assert cancel(((H-t**2*Y0)*Z0).subs({H:Q*I**2*A/a+t**2*Y0,Z0:S/(m*I)})-Q*I*A*S/(a*m))==0
print('Transfer identity and short denominator cancellation passed')
