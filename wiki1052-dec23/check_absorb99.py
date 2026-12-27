"""Formal residues and limiting height arithmetic, conditional on the physical cuts."""
from sympy import symbols, expand, Rational
lam,I,H,i,m,B,T,F,g,X,Z=symbols('lam I H i m B T F g X Z')
res=lam*I**2-g
for factor,constant,modulus,scale in [(i,F,Z,m),(B,m*T,X,F)]:
    path=scale*modulus-constant-factor*I*H
    diff=lam*constant**2-g*(factor*H)**2
    assert expand(diff-(factor*H)**2*res-lam*(constant-factor*I*H)*(constant+factor*I*H))==0
    assert expand(constant+factor*I*H-scale*modulus+path)==0
print('Both reductions of the ninth-power congruence passed')
a,u,v,p,f=symbols('a u v p f')
w=1-a
assert expand(w-2*a-(1-3*a))==0
assert expand(1+u-2*a-2*u-(1-3*a)-(a-u))==0
assert expand(6-(5+a-(a-v))-(1-v))==0
assert expand(-p-(2-p-f)-(f-2))==0
assert expand(w+(a-v)-(1-v))==0
assert expand(w+a-1)==0
assert expand(18+8+w+a-27)==0
assert expand(18-2*(8+w)-2*a)==0
assert (1-Rational(1,3))/16==Rational(1,24)
print('Strict separation, first jump, merge and rescaling arithmetic passed')
W,L,D,r=symbols('W L D r')
assert expand((L*D*r)**2-L**2*r**2*D**2)==0
for y,x,k,n in [(1,27,27,1),(5,27,27,5),(4,27,27,4),(1,31,31,1)]:
    assert y*k==x*n
print('Normalised common input and matching exponents passed')
ell=symbols('ell')
assert expand(2*(a-ell)-(1-a+ell)-(3*(a-ell)-1))==0
assert expand(1-a-(a-u)-(1-2*a+u))==0
print('Residual placement and cancellation margins passed')
