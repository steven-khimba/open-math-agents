"""Exact conic, norm, denominators and linear coefficients. No limiting claims."""
from sympy import symbols, expand, cancel, fraction, Rational
P,Q,I,T,t,K,r,H,Lam,kappa,L,delta=symbols('P Q I T t K r H Lam kappa L delta')
D=r**3/Lam
Y=(T*D/P-K)/(T+P*Q*r)
h=t**2*delta
b=I**2*T**2
Ht=Q*I**2*P*(K+T*Y)/r+t**2*Y-h/P
lhs=T*H+t**2*K+Q*h*r-Q*b*r**2/Lam
rhs=(Q**2*I**2*K+t**2*T*kappa/L)*P**2-P*Q*r*H
assert cancel((lhs-rhs).subs(H,Ht)-t**2*T*(D-kappa*P**3/L-delta)/P)==0
print('Quadratic elimination passed')
a,c,z=symbols('a c z')
prod=(a+c*r+z*r**2)*(a**2+c**2*r**2+z**2*r**4-a*c*r-a*z*r**2-c*z*r**3)
assert expand(prod-a**3-c**3*r**3-z**3*r**6+3*a*c*z*r**3)==0
P0,n=symbols('P0 n')
N=a**3+Q**3*h**3*Lam*delta-Q**3*b**3*delta**2/Lam+3*a*Q**2*h*b*delta
assert fraction(cancel(N.subs(a,n/P0)*P0**3*Lam))[1]==1
print('Norm and denominator passed')
p,s,w,q=symbols('p s w q')
e=p+s+w+q
base=e+3*p+4*w+q
C=3*p+2*s+2*w+2*q
B=3*p+2*s+6*w+3*q
assert expand(base+3*(C+B/2))==35*p/2+10*s+20*w+25*q/2
assert expand(base+6*C-22*e+9*s+5*w+8*q)==0
assert (14+Rational(5,4))/22==Rational(61,88)
assert (8-Rational(61,88))/16==Rational(643,1408)
print('Both budget branches and rescaling passed')
