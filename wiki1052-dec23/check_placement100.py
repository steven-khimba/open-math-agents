"""Linear margins and signed comparison, conditional on the limiting cuts."""
from sympy import symbols, expand, Rational
a,b,p,P,d,u,v,j,t,g,z,f=symbols('a b p P d u v j t g z f')
ell=a-b
w=1-a
assert expand(1+a-(1-b)-(a+b))==0
assert expand(8-(f+1-a)-(f-2)-(9+a-2*f))==0
assert expand((1-u-d-P)+(P-p)-(1-d-u-p))==0
assert expand(p+t-ell-(3*b-(2*b-p)-(a-v-t)-v))==0
assert expand((-p-j-t)-(2+w-p-f)-(f-4+1+a-j-t))==0
assert expand((-p-j-t)-(-j-g-ell)-(g+ell-p-t))==0
assert expand((-p-j-t)-(-t-z)-(z-p-j))==0
print('Output and input budgets and three separation margins passed')
r=Rational(1,3)
assert 1-r==2*r and 3*r==1 and 2*r+r==1
A,m,F,e,S,Q,T=symbols('A m F e S Q T')
assert expand(A*m*Q*(F/Q-e*S/(T*A*m))-(A*m*F-e*S*Q/T))==0
print('Endpoint saturation and signed numerator passed')
c1,c2,c3,c4,N,Z,S,C,H,U,m,Q=symbols('c1 c2 c3 c4 N Z S C H U m Q')
from sympy import cancel
X=c1*N+c2
Y=c3*Z+c4
assert cancel(Q/H*S*(1/c1-N/X)-Q/H*S*c2/(c1*X))==0
assert cancel(m/U*C*(1/c3-Z/Y)-m/U*C*c4/(c3*Y))==0
long=2*r+j+t+2-f
assert expand(long.subs({j:r,f:4})-(-1-r+t)-r)==0
assert expand(long.subs({t:r,f:4+j})+1)==0
assert expand(8-(2*r+4+j+j+1+2)-(r-2*j))==0
print('Affine corrections, strict sign margin and final budget passed')
