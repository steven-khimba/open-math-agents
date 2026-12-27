"""Exact algebra and linear margins in Sign87, conditional on the cut lemmas."""
from sympy import symbols, expand, cancel, Rational as R
I,W,W0,C,b,a,g,A,T,U,F,Q,l=symbols('I W W0 C b a g A T U F Q l')
B=b+a*I+g*I/W
E=A+T*g*I**2*l/W
L=Q*(b*W+a*I*W+g*I)*(A*W+T*g*I**2*l)-U*F*W**2
assert cancel(L-Q*W**2*(B*E-U*F/Q))==0
res=W0**2*(Q*b*A-U*F)
assert expand(L.subs(W,W0+C*I)-res).coeff(I,0)==0
print('Cleared quadratic comparison and reduction modulo I passed')
e,v,t,y,w=symbols('e v t y w')
x=1+e
j=1+v
assert expand(w+x-y+y-1-(w+x-1))==0
assert expand(2*v+t+x-j-(v+t+e))==0
assert expand(R(3,8)-(v+t+e)-(R(1,4)-t-e)-(R(1,4)-e-2*v)/2-e/2)==0
assert R(3,8)<R(1,2)
assert 1+R(1,4)+R(1,2)-1-4==-R(13,4)<-R(5,2)
assert R(1,2)/16==R(1,32) and R(3,2)/16==R(3,32)
print('Cut, sign separation, error and unit conversions passed')
assert R(30,61)*(1+R(1,60))==R(1,2)
assert expand(2*(7*(x-1)/2+8*(2-x-w)-2)-(21-9*x-16*w))==0
assert (21-9*R(3,2))/16==R(15,32)<R(30,61)
assert R(30,61)/16==R(15,488)<R(1,32)
print('Uniform bound and rescaling passed')
