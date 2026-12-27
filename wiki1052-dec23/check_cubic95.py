"""Exact algebra and height checks for Cubic95. Cut hypotheses are external."""
from sympy import symbols, expand, cancel, Rational as F, Poly
A,C,V,I,n,beta,alpha,B,U,L,g,d,l=symbols('A C V I n beta alpha B U L g d l')
eta=A*(alpha*C+beta)-C*B
assert expand(eta*V-beta*n-C*(beta*I-(B-alpha*A)*V)-beta*(A*V-I*C-n))==0
assert expand(A*(d*C-g*V)-l*C**2+g*n-C*(d*A-l*C-g*I)+g*(A*V-I*C-n))==0
print('Affine residue and quadratic division identities passed')
y,z=symbols('y z')
for j in (7,9):
    D=sum(y**(j-1-i)*z**i for i in range(j))
    assert expand((y-z)*D-y**j+z**j)==0
    assert expand(D.subs(y,z)-j*z**(j-1))==0
t,a,b,c,x=symbols('t a b c x')
for k in (1,2,3):
    P=t+sum([a,b,c][i-1]*x**i for i in range(k,4))
    p=Poly(P**9-t**9,x)
    assert all(p.nth(i)==0 for i in range(k))
    assert expand(p.nth(k)-9*t**8*[a,b,c][k-1])==0
print('Seventh and ninth differences, all three cubic multiplicities passed')
h=F(2,3)
w=2*h
assert w+4+F(8,3)==8 and w-F(8,3)-w < -2
assert w+2-w-4==-2 and w+h==2
assert 24+2+w+h==7*4 and 27*h==18 and w/16==F(1,12)
print('Two cuts, separation threshold and power heights passed')
