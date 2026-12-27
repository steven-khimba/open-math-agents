"""Exact congruence, common expansion and height checks for Long89."""
from sympy import symbols, expand, cancel, Rational as F
m4,i4,B4,T4,U4,Z,G,Y,a0,S,N,L,H=symbols('m4 i4 B4 T4 U4 Z G Y a0 S N L H')
K=U4*B4-m4*i4*T4
assert expand(m4*B4*Z-U4*i4*G-K-m4*(B4*Z+i4*T4-U4*Y)-U4*(m4*Y-i4*G-B4))==0
assert cancel(((N*m4*B4*Z/a0-L*S*K).subs({N:L*a0*S+G*H,Z:(U4*i4*G+K)/(m4*B4)}))/G-L*S*U4*i4-H*(U4*i4*G+K)/a0)==0
print('Path elimination and cancellation passed')
Q,e,E,m,T,l,A,B,C,k=symbols('Q e E m T l A B C k')
assert cancel(Q*m*((e+S/m)*(E+T*l*S/m)-e*E)-Q*e*T*l*S-Q*E*S-Q*T*l*S**2/m)==0
assert expand(k*G*C-Q*e*T*(A*G+B*C)-G*(k*C-Q*e*T*A)+Q*e*T*B*C)==0
print('Expansion and isolation of the departure passed')
v,j=symbols('v j')
x=2-v
assert expand(x+v-j-(2-j))==0
assert expand(x+v-(2+v)+v)==0
assert expand(v+x+2*v-(2+v)-v)==0
assert expand(-v-2+2+2*v-v)==0
print('Height arithmetic passed')
W,Z,c,d,cp,dp,alpha,beta,K=symbols('W Z c d cp dp alpha beta K')
assert expand(Z*(alpha*W*(cp*Z+dp)+beta*(c*W+d))-
              ((alpha*K*cp+beta*d)*Z+K*(alpha*dp+beta*c))-
              (W*Z-K)*(alpha*(cp*Z+dp)+beta*c))==0
print('Signed affine reduction passed')
e,s,r=symbols('e s r')
assert expand((e-s)+(1-s)+2*s-(1+e))==0
assert expand((7*e/2+9*r/2).subs(r,F(1,2)-e)-(F(9,4)-e))==0
assert expand((7*e+r).subs(r,F(1,2)-e)-(F(1,2)+6*e))==0
assert (1+F(1,4))/16==F(5,64)
print('Zero-input boundary estimates and rescaling passed')
