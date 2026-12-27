"""Exact identities and slack certificates, conditional on the limiting cut lemmas."""
from sympy import symbols, expand, cancel, Rational as F
m,i,B,T0,T1,Z,G,Y,M,N,C,P,rho,L=symbols('m i B T0 T1 Z G Y M N C P rho L')
assert expand(m*B*Z-T1*i*G-T1*B+m*i*T0 -
              (m*(B*Z+i*T0-T1*Y)+T1*(m*Y-i*G-B)))==0
diff=N*m*B*Z/M-C*P*rho*(T1*B-m*i*T0)
assert cancel(diff.subs({N:C*M*P*rho+G*L,Z:(T1*i*G+T1*B-m*i*T0)/(m*B)})-
              G*(L*(T1*i*G+T1*B-m*i*T0)/M+C*P*rho*T1*i))==0
print('Path elimination and cleared complementary congruence passed')
e,s,w,p,r,t,D,d,gap,a,ap,bp,b1,h,k,d8=symbols('e s w p r t D d gap a ap bp b1 h k d8')
x=1+e
j=1+s
b=4-D-j
g=2+gap
assert expand(x+b-p-g+d+a-(2+d)-(e+a-p-D-gap-s))==0
assert expand(e-s+1-s-p+2*s-(x-p))==0
assert expand(e-s+2*s-j-(e-1))==0
assert expand(7*d8+8*r-8*ap-2-(7*d8+bp+k+7*b1+h-2-ap)-
              (7*(bp-b1)+7*(h+k)+ap+8*(r-ap-bp-h-k)))==0
print('Height margins and seventh-power budget passed')
lower=7*d8+8*r-8*ap
assert expand(7*e/2+9*r/2-lower-(7*(e-s-2*d8)/2+7*(s-r)/2+8*ap))==0
assert expand(7*e-7*w+r-lower-(7*((e+a-p-D-gap-s)+(p-w)+gap+(s-r)+(D-d8)+(ap-a))+ap))==0
assert expand((7*e/2+9*r/2).subs(r,F(1,2)-e-w)-(F(9,4)-e-9*w/2))==0
assert expand((7*e-7*w+r).subs(r,F(1,2)-e-w)-(F(1,2)+6*e-8*w))==0
assert expand((7*e-7*w+r).subs(e,1-w-r-t)-(7-14*w-6*r-7*t))==0
assert F(5,14)/16==F(5,224) and F(3,2)/16==F(3,32)
print('Two incompatible bounds, upper endpoint and rescaling passed')
