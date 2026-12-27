"""Exact residue, linear margins and endpoint polynomial in Seventh84."""
from sympy import symbols, expand, cancel, Poly, Rational as F
u,v,z,c,q,m,n,R=symbols('u v z c q m n R')
factor=sum(v**(6-i)*c**i for i in range(7))
assert expand((v-c)*factor-v**7+c**7)==0
assert expand(factor.subs(c,v)-7*v**6)==0
assert expand(m*n*(z*c)**7-q*R*z**7-z**7*(m*n*v**7-q*R)+z**7*m*n*(v-c)*factor)==0
print("Seventh-power residue and derivative passed")
e,w,a,b,b1,h,k,d=symbols('e w a b b1 h k d')
r=a+b+h+k
assert expand(7*e+r-8*a-(7*d+b+k+7*b1+h)-7*(e-r-d)-7*(b-b1)-7*(h+k))==0
assert F(4,7)/16==F(1,28) and F(1,4)/16==F(1,64)
assert 7*(2-3*F(4,7))==2
print("Mass bound and conversions passed")
A,C,D,G,t,K,J,L,S,x=symbols('A C D G t K J L S x')
p=Poly((A*t*(1-C*x)+(D+G*t)*x**2)**7-K-J*x**14,x)
assert expand(p.nth(1)+7*C*(A*t)**7)==0
assert expand(p.nth(14)-(D+G*t)**7+J)==0
reduced=Poly(L*p.nth(14)-7*C*S*K-L*(G/A)**7*p.nth(0),t)
assert reduced.degree()==6 and cancel(reduced.LC()-7*L*D*G**6)==0
assert 6*F(2,7)<2
print("Endpoint first correction, constant term and degree-six cancellation passed")
