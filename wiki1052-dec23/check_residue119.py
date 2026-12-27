"""Check the modulus substitution, comparison and exact linear certificates."""
from sympy import symbols, expand, cancel, Rational
Q,I,T,t,L,D,K,Y,Z,kappa,La,P,r=symbols('Q I T t L D K Y Z kappa La P r')
relation=L*t**3*Q**3*I**3*(r**3-La*(kappa*P**3/L+D))
assert cancel(relation.subs({r:I*T/t,P:-t/(Q*I)})-(L*Q**3*I**6*T**3+La*kappa*t**6-La*L*t**3*Q**3*I**3*D))==0
assert cancel(I*(K+T*Y)/Z*(Z*Y)-I*(K+T*Y)*Y)==0
a,a1,P0,P1,R0,R,J=symbols('a a1 P0 P1 R0 R J')
N=cancel(a**2*Q*a1*P0**3*P1**2*((J+t*R/a)*T*kappa/(Q*a1*P0**3*P1**2)-I*(K+T*R0/(a*P0))*R0/(a*P0)))
assert expand(N.subs(a,0)+I*Q*T*a1*P0*P1**2*R0**2)==0
print('Full product substitution and negative residue passed')
p,s,w,q,d,l,j=symbols('p s w q d l j')
e=p+s+w+q
A=4*p+s+5*w+2*q+3*d-8
B=4-l-j-d
C=3*p+2*s+2*w+2*q
C1,C2=2*l+2*C-4,j+C-4
D1=2*j+3*p+2*s+6*w+3*q-4
E=3*p+3*s+7*w+4*q-l-d
F=2*l+3*p+3*s+2*w+2*q+d-8
G=l+e+2*p+s-4
for expr,cap,res in [(2*A+2*(E-4)+4*B+3*C1+4*C2,44,36),
                     (3*B+3*F+D1+3*(2-l),12,10),
                     (5*A+E+14*B+7*D1+15*G,89,72)]:
    gap=expand(cap*e-res-expr)
    assert gap==sum(gap.coeff(x)*x for x in (p,s,w,q,l,j,d))
    assert all(gap.coeff(x)>=0 for x in (p,s,w,q,l,j,d))
    print('Certificate',res,cap,'unused terms',gap)
assert (8-Rational(72,89))/16==Rational(40,89)
