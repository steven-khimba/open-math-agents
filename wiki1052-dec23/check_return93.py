"""Exact tests for Return93. The limiting cut estimates are hypotheses."""
from sympy import symbols, expand, cancel
P,F,K,rho,N,m,B,C,L,G,T,U,R=symbols('P F K rho N m B C L G T U R')
path=U*G-m*T-B*R
lift=F*K*P*rho-N*m*B*C-L*G
eq=P*(U*F*K*rho-L*B*R/P)-m*(U*N*B*C+L*T)
assert cancel(eq-U*lift-L*path)==0
print('Return substitution with full quotient and incoming factor passed')
e,p,s,D,d,gap,a,r,u=symbols('e p s D d gap a r u')
x=1+e
b=3-s-D
g=2+gap
f=4+u
n=e-s-D-u
E=e+a-p-D-gap-s
assert expand(n-(b+x-f))==0
assert expand(E-(x+d+a+b-p-g-2-d))==0
assert expand(n+1-s+a-E-(1-s-u+p+gap))==0
assert expand(1-s-u+p+gap-(1-e)-(n+D+p+gap))==0
margin=d+n+1-s+a-x
assert expand(margin+(gap-d)+(r-a)+(s-gap-r)+s+D+u)==0
print('Strict dominance and final slack certificate passed')
