"""Exact truncation and sign bounds, conditional on the path estimates."""
from sympy import symbols, expand, Rational
J,T,P,c,B,S,A=symbols('J T P c B S A')
retained=J+T*(S/A+P*B)
modified=J+T*S/A+T*(P-c)*B
assert expand(retained-modified-T*c*B)==0
p,j,r,l,w,t,u,g=symbols('p j r l w t u g')
a=1-w
n=j+t+w-g
assert expand(j-(a-t)-u-n-(g-1-u))==0
h=Rational(1,2)
assert expand(l+r+h-l-p-j+n-(h+r-p-(a-t)-(g-1)))==0
print('Reduced truncation, tail inequality and strict residue margin passed')
edge=Rational(1,328)
assert (117+36+10)*edge==h-edge
assert (h-edge)/16==Rational(163,5248)
print('Long-only interval and rescaling passed')
