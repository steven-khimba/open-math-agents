"""Symbolic identities and exact linear margins for Spread117."""
from sympy import symbols, expand, cancel, Rational
P,P0,Q,I,J,T,Tp,M,m,R0,a,d,Y,K,X,Z,L,kappa,Lam=symbols('P P0 Q I J T Tp M m R0 a d Y K X Z L kappa Lam')
Y=R0/(a*P0)
H=Q*I*(J+Tp*(P*Y+d))+Tp**2*Y
assert cancel(H-Q*I*(J+Tp*d)-Tp*M*m*R0/P0-Tp*Y*(P*Q*I+Tp-M*a*m))==0
A=Tp**2*T/Q+Q*I**2*K*L/kappa
B=I**2*T**2
Ys=T*Z**2/(Lam*Q)
Hs=Q*I**2*(K+T*Ys)/Z+Tp**2*Ys
assert cancel((Hs-(A*Z**2+B*Z)/Lam).subs(kappa,Z**3*L/Lam))==0
A,B=symbols('A B')
h=(A*Z**2+B*Z)/Lam
F=h**3-3*A*B*kappa*h/(Lam*L)-A**3*kappa**2/(Lam*L**2)-B**3*kappa/(Lam**2*L)
assert cancel(F.subs(kappa,Z**3*L/Lam))==0
print('Cancellation, cubic coordinates and norm identity passed')
p,s,q,w=symbols('p s q w')
e=p+s+q+w
C=3*p+2*s+2*w+2*q
B0=3*p+2*s+6*w+3*q
den=3*q+p+2*e+2*(4*w+q)+2*(3*p+2*s)
base=expand(den+s+w+q)
assert base==9*p+7*s+8*q+11*w
assert expand(base+4*C)==21*p+15*s+16*q+19*w
assert expand(base+2*C+B0)==18*p+13*s+15*q+21*w
assert (8-Rational(4,7))/16==Rational(13,28)
assert 21*Rational(4,7)-4==8
print('Denominator, two output cases and rescaling passed')
# Check the claimed common multiple after removing small factors.
# Set a1=1 and absorb the denominator of H into the formal numerator N.
from sympy import fraction
N,P1=symbols('N P1')
L=P0**3*P1**2
A=Tp**2*T/Q+Q*I**2*K*L/kappa
B=I**2*T**2
h=N/P0
F=h**3-3*A*B*kappa*h/(Lam*L)-A**3*kappa**2/(Lam*L**2)-B**3*kappa/(Lam**2*L)
assert fraction(cancel(F*Q**3*kappa*Lam**2*L**2))[1]==1
print('Common denominator verified by independent symbolic clearing')
