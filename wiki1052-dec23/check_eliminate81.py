"""Exact algebra and linear endpoint checks, independent of limiting steps."""
from sympy import symbols, expand, cancel, Rational as F
A,C,I,V,U,Lam,n,gamma,delta,Y,k=symbols('A C I V U Lam n gamma delta Y k')
theta=I*Y-k*Lam*U
L=delta*C-gamma*V
res=Lam*(Y*C*V-k*U*L)-delta*n*Y-theta*L
assert expand(res-Y*(V*(Lam*C+gamma*I-delta*A)-delta*(I*C+n-A*V)))==0
P,c,d0,d1,d2=symbols('P c d0 d1 d2')
assert cancel((d1*P/A+d0/A+d2*P/A**2-d1*U).subs(P,c+A*U)
              -(d2*U/A+(d1*c+d0)/A+d2*c/A**2))==0
print("Positive correction and signed elimination identity passed")
w=F(2,3)
assert 2*w-1==1-w and w/16==F(1,24)
for w in (F(60,119),F(2,3),F(18,19)):
    assert (2*w-1)+(1-w)-w==0
    assert 2*w-1-w<0 and 1-w>0
print("Height cancellation and unit conversion passed")
