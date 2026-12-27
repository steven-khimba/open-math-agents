"""Check the two reductions and polynomial division in Strict123."""
from sympy import symbols, expand, cancel, div, Poly
y,a,b,V,h,f,g,C,D,alpha,beta,E=symbols('y a b V h f g C D alpha beta E')
W=a*y-b
z1=h/y+f/W+g/(W*V)
z2=h/y+f/V+g/(W*V)
assert cancel(z1-(h+f/a)/y-f*b/(a*y*W)-g/(W*V))==0
J=D*(h*W+f*y)-C*y*W
assert cancel((D*z1-C)*y*W-J-g*D*y/V)==0
D=C*y/h+beta
assert cancel((D*z2-C)*y*W*V-h*beta*W*V-D*y*(f*W+g))==0
q,r=div(Poly(E-D*y*(f*W+g),y,domain='EX'),Poly(h*beta*W,y,domain='EX'))
assert q.degree()==2 and r.degree()==0
assert cancel(E-D*y*(f*W+g)-h*beta*W*q.as_expr()-r.as_expr())==0
print('Both short expansions and quadratic division passed')
for content in range(-10,11):
    for const in range(1,11,2):
        for value in range(1,65):
            if content*const % 2==0:
                assert content*value % 2==0
print('Primitive constant parity samples passed')
