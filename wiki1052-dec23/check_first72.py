"""Exact algebraic checks, with variables representing the path products."""
from sympy import symbols, expand, cancel, diff, resultant, factor
P,Q,T,E,K,alpha,lam,y,j,H,H1,C,Delta,d=symbols('P Q T E K alpha lam y j H H1 C Delta d')
u=T**2*lam/Q
r=alpha*P+E
L=T/Q+P*r
eq=H*L-u*r**2-P**2*K
h=H-K/alpha
assert cancel((h-u*alpha)*L-((u*alpha-K/alpha)*P*E+u*E**2-(u*alpha+K/alpha)*T/Q)-eq)==0
eq3=alpha*j*P**2+((H1-2*u*alpha)*y+j)*E*P+(H1*y+j)*T/Q-u*y*E**2
assert cancel((y*eq.subs(H,H1+j/y)-eq3).subs(H1,u*alpha+K/alpha))==0
eq4=H*E-2*u*alpha*E-T*Delta-C*P
assert cancel(P*eq4.subs({Delta:(T*lam*E**2-H)/(P*Q),C:u*alpha**2-alpha*h})-eq)==0
assert cancel(eq4.subs(P,(T*lam*E**2-H)/(Q*Delta))-(H*(E+C/(Q*Delta))-C*T*lam*E**2/(Q*Delta)-2*u*alpha*E-T*Delta))==0
print("Both rational expansions and the two boundary identities passed")
third=diff((y*y-d)**3,y,3)
assert expand(third-120*y**3+72*d*y)==0
res=factor(resultant(third,diff(third,y),y))
assert res/d**3!=0 and (res/d**3).is_number
print("Third derivative has simple roots for nonzero d. Resultant",res)
I,Tp,X,Z=symbols('I Tp X Z')
assert cancel(eq.subs(E,X*P-alpha*P)-(H*T/Q-P**2*(u*X**2-H*X+K)))==0
h0=T*lam/Q*H/u*Q*I/Tp
j0=-T*lam/Q*K/u
assert cancel(T*lam/Q*X**2-h0*Tp*X/(Q*I)-j0-(T*lam/(Q*u))*(u*X**2-H*X+K))==0
print("Quadratic norm and affine comparison passed")
