"""Exact checks for Merge80. Does not verify asymptotic extraction."""
from sympy import symbols, expand, cancel, Rational, gcd, diff
A,U,V,b,c,Y,alpha,beta=symbols('A U V b c Y alpha beta')
P=c+A*U
H=b+A*V
L=c*V-b*U
assert expand(V*P-L-U*H)==0
F=lambda t: alpha*t**17+beta
assert expand(V**17*F(P)-F(L+U*H)+beta-beta*V**17)==0
assert gcd(F(Y),diff(F(Y),Y),Y)==1
print("Elimination identity and simple roots passed")
T0,T1,m,i,B=symbols('T0 T1 m i B')
W=(m*Y-B)/i
Z=(T1*Y-i*T0)/B
N=(m*Z-T1)/i
assert cancel(T1*W-m*T0-B*N)==0
assert cancel(N.subs(Y,i*T0/T1)+T1/i)==0
assert cancel(N.subs(Y,B/m)+m*T0/B)==0
assert cancel(W*Z-Y*N-T0)==0
print("Both match residues and boundary defect passed")
w=Rational(18,19)
assert 2*w-1==17*(1-w)
assert w/16==Rational(9,152)
assert Rational(15,476)*16>Rational(1,2)
print("Normalised endpoint conversion passed")
