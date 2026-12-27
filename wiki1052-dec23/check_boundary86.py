"""Check the algebra and linear margins in Boundary86."""
from sympy import symbols, expand, Rational as F
P,c,H,beta,delta,T,J,U=symbols('P c H beta delta T J U')
E=J+T*(delta+P*beta/H)
assert expand((E-T*c*beta/H).subs(P,c+H*U)-J-T*delta-T*beta*U)==0
x,y,e,t,j,p,l=symbols('x y e t j p l')
assert expand((x-y)+(y-1)-(x-1))==0
assert F(1,2)+F(1,4)==F(3,4)<1
assert expand((2-j-p)+(p+t-j)+(F(1,4)-e-t)-(F(1,4)-e-2*(j-1)))==0
assert expand(F(3,4)-(F(1,2)+l+e)-(t-l)-(F(1,4)-e-t))==0
print('Prefix reduction, residue size, cut and surviving inequalities passed')
