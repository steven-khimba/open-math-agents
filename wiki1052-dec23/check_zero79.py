"""Exact checks for Zero79. These do not verify the limit arguments."""
from sympy import symbols, expand, cancel, gcd, diff
T,I,U,M,F,A,R,S,m,P,Q,B,D,L,J,d=symbols('T I U M F A R S m P Q B D L J d')
N=T*I*L*A*S-U*m*R
leg=M*(U*m*(F*R+d*P)-T*I*L*F*A*S)-I**2*T**2*L+U*J
assert expand(leg-(M*U*m*d*P-I**2*T**2*L+U*J-M*F*N))==0
eps,err=symbols('eps err')
assert expand((U*J-I**2*T**2*L).subs(J,err-T*I*L*eps)-U*err+(U*T*I*eps+I**2*T**2)*L)==0
print("Long quarter and noncancelling coefficient passed")
V,Z,H=symbols('V Z H')
W=(m*T+B*P)/U
Z=(U+I*P)/m
assert cancel((W*Z).subs(P,0)-T)==0
assert cancel((W*Z).subs(P,-U/I))==0
assert cancel((W*Z).subs(P,-m*T/B))==0
poly=V*P**17+H
assert gcd(poly,diff(poly,P),P)==1
print("Complementary parametrisation and square-free merge polynomial passed")
