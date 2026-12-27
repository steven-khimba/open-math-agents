"""Exact slack identities for Half85. The limiting lemmas are assumed."""
from sympy import symbols, expand, Rational as F
x,w,r,t,b,j,f,d=symbols('x w r t b j f d')
e=x-2*w
assert expand(x-1-r-2*d-((b-f+x)+(8-b-j-f)+(j-1-r)+2*(f-4-d)))==0
assert expand(9-10*w-4-(2*(7*d+8*r-2)+7*(x-1-r-2*d)+8*(2-w-x-r)+(e-r)))==0
assert expand((w+e+t).subs(t,2-x-w-r)-(2-2*w-r))==0
print('Departure, combined slack and boundary identities passed')
assert 7*F(1,4)<2 and 8*F(1,4)==2
assert F(1,2)/16==F(1,32) and F(5,4)/16==F(5,64)
print('Boundary margins and conversions passed')
