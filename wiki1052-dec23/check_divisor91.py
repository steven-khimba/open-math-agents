"""Exact identities and slack certificates in Divisor91. No limiting hypotheses tested."""
from sympy import symbols, expand, cancel, Rational as R
mu,nu,X,T,Tp,U,Z,C,i,B,L,m4,i4,B4,T4,N,H,K=symbols('mu nu X T Tp U Z C i B L m4 i4 B4 T4 N H K')
assert expand(mu*(X+T)-nu*X-((mu-nu)*X+mu*T))==0
A=L*mu*B4
psi=mu*T*i4*N*m4*B4
J=L*K+H*T/Tp
eq=(A*U*B+H*U*B/Tp)*Z-U*i*psi*C+U*i*L*K+H*U*i*T/Tp
assert cancel(eq/U-B*(A+H/Tp)*Z+i*(psi*C-J))==0
eq0=eq.subs(H,-L*K*Tp/T).subs(K,mu*T*B4-m4*i4*T4)
assert cancel(eq0*T/(U*C*m4*i4*T4)-(B*L*Z/C-mu*T*T*i*N*B4/T4))==0
print('Adjacent defects, divisor equation and zero remainder cancellation passed')
e,w,D,d,a,ap,r,v,y,h,k,b,b1=symbols('e w D d a ap r v y h k b b1')
base=7*y+8*r-9*ap
assert expand(base-(7*y+b+k+7*b1+h-ap)-7*(b-b1)-7*(h+k)-8*(r-ap-b-k-h))==0
cap=7*e/2+r-7*d/2-7*v-2*a
assert expand(cap-base-7*(e-2*r-d-2*v+2*a-2*y)/2-9*(ap-a))==0
slack=e-D+2*d+2*a-1
first=7*e/2-w-D-3*d/2
second=R(7,2)-7*e/2-8*w+5*D/2+9*d
assert expand(first-cap-slack-(1-e-w-r)-7*v)==0
assert expand(second-base-7*(D-y)-8*(1-e-w-r)-9*(ap-a)-9*slack/2)==0
assert expand(first+second-4-(R(3,2)*D+R(15,2)*d-R(1,2)-9*w))==0
assert expand(7*(e-R(3,5)-4*w/5)/2-(first-2)-(D+3*d/2-R(1,10)-9*w/5))==0
assert (1+R(4,7))/16==R(11,112) and R(1,2)-R(11,112)==R(45,112)
print('Full seventh-power coefficient, dichotomy bounds and rescaling passed')
