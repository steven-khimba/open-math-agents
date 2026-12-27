"""Exact algebra and linear height checks for the eighth endpoint."""
from sympy import symbols, expand, cancel, Rational as R
I,C,n,l,k,F,T,D=symbols('I C n l k F T D')
assert expand(C*(k*D**2*F-l*I**2*T**2)+l*I*T**2*(I*C+n)-(k*D**2*F*C+l*n*I*T**2))==0
w,h,p,j,b,g,f,d=symbols('w h p j b g f d')
assert expand(h-2+2-w-(h-2*w+w))==0
assert expand(2+d-(b+2-f+d)-(4-b-j)-(f-4)-j)==0
assert expand(2+d-(j+d+b-p-g)-(4-b-j)-p-(g-2))==0
assert 16/2==8 and 18==9*2
print('Cancellation and departure congruence margins passed')
A,Lam,delta,gamma,U,V,Y,q,theta=symbols('A Lam delta gamma U V Y q theta')
L=delta*C-gamma*V
assert expand(I*L-Lam*C*V+delta*n-delta*(I*C+n-A*V)+V*(Lam*C+gamma*I-delta*A))==0
assert expand(Lam*(Y*C*V-q*U*L)-delta*n*Y-theta*L-Y*(Lam*C*V-delta*n-I*L)-L*(I*Y-q*Lam*U-theta))==0
assert expand(2*w-2+(2-w)-w)==0
assert expand(2*w-2+2*(2-w)-w-(2-w))==0
assert expand(2*w-(w+2)-(w-2))==0
assert R(4,3)/16==R(1,12)
print('Final elimination, correction heights and endpoint conversion passed')
