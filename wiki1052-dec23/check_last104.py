"""Conditional height estimates for Last104."""
from sympy import symbols, expand, Rational
h=Rational(1,2)
j,t,f,z,g=symbols('j t f z g')
e=1-j-t
assert expand(e+j+t+5*h-f-(7*h-f))==0
assert expand(e+h+j-z-1-(h-t-z))==0
assert expand(e+h+t-g-(3*h-j-g))==0
assert 7*h-4==h-1==3*h-2==-h
assert 5*h-5>-3
print('Three strict denominator margins and signed remainder passed')
assert 4+h+3+h==8
assert 4+3*h+2+h==8
assert (8-3*h+2)/2==Rational(17,4)
print('Two placements and surviving quarter bound passed')
