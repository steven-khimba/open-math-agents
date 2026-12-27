"""Exact identities and height checks for Affine90. Cut assumptions are external."""
from sympy import symbols, expand, cancel, Rational as F
N,T,m0,P,rho,G,L,C,mu,W,Z,k,eta=symbols('N T m0 P rho G L C mu W Z k eta')
lift=(N*C-T*mu*k*P*rho-G*(L*C+T*mu*P*rho/eta))
assert cancel(lift.subs({N:T*m0*P*rho+G*L,C:mu*W*Z/m0}).subs(G,eta*(W*Z-k)))==0
print('Lift after multiplication by the complementary output passed')
c,d,cp,dp,H,A,B=symbols('c d cp dp H A B')
eq=(A*d+H*cp)*Z-B*c*C+A*k*c+H*dp
assert expand(eq.subs(dp,c*W+d-cp*Z).subs(H,c*rho-A*Z)-
              c*((c*W+d)*rho-A*(W*Z-k)-B*C))==0
U,B2,m2,T2=symbols('U B2 m2 T2')
assert cancel((U*B2/T2)/(U*B2/m2)-m2/T2)==0
print('Affine elimination and coefficient ratio passed')
e=F(1,4)
assert 3-e+1+e-4==0 and 1+e+1-e==2
assert e+(1-e)==1 and e<1<1+e
assert (1+e)/16==F(5,64) and F(1,2)-F(3,32)==F(13,32)
print('Strict margins and unit conversions passed')
m,F0,psi,L,K=symbols('m F0 psi L K')
rel=F0*P*rho-psi*C-A*W*Z+L*K
eq2=(A*d+H*cp)*Z-c*psi*C+c*L*K+H*dp
sub={H:c*F0*rho-m*A*Z,dp:P-cp*Z,d:m*P-c*W}
assert expand(eq2.subs(sub)-c*rel)==0
ee,s,v,n,a,t,p,D,delta,d4,r,w=symbols('ee s v n a t p D delta d4 r w')
E=ee+a-p-D-delta-s
assert expand(v+n+2*d4+2*a+1-s-d4-(1+v)-(n-s+d4+2*a))==0
assert expand(ee+v+d4+2*a+1-s-D-p-delta-(1+v)-(E-a+d4+2*a))==0
assert expand(7*(ee-2*r-delta-2*v+2*a)/2+8*r-8*a-(7*ee/2+r-7*delta/2-7*v-a))==0
assert expand(7*ee/2+(1-w-ee)-(5*ee/2+1-w))==0
assert (5*F(3,32)-F(7,16))/2==F(1,64)
print('Variable-size elimination, heights and endpoint bound passed')
