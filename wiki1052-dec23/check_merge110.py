"""Conditional residues and output budget inequalities."""
from sympy import symbols, expand, Rational
k,l,u,d,w,e=symbols('k l u d w e')
m,c,b,T,i,N=symbols('m c b T i N')
x=c*m+b*T
y=b*i*N
assert expand((x+y)**9-x**9-y*sum((x+y)**j*x**(8-j) for j in range(9)))==0
assert expand(8-(4+1+u+k+Rational(1,2)+l+2+d+k)-(Rational(1,2)-2*k-u-l-d))==0
assert expand(2*(w+e)+e/9-2*(w+Rational(19,18)*e))==0
print('Cleared ninth power, disjoint budget and merge margin passed')
