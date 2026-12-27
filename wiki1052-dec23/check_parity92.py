"""Exact algebra and linear certificates in Parity92, conditional on the path estimates."""
from sympy import symbols, expand, cancel, Rational as R
b,c,m,h,i,j,t,u,T,U,W,g,L,N,K,M,Y,G,P=symbols('b c m h i j t u T U W g L N K M Y G P')
# b,c=B2,B4; m,h=m2,m4; i,j=i2,i4; t,u=T2,T4; T,U=T2',T4'
assert cancel((b*L*h*g*c/(U/t)-(t*U/u)*i*N*c)*u*U/(c*t)-(b*L*h*g*u-U**2*i*N))==0
assert expand(K*(U*j*N+M*L)-
              (K*U*j*(N-M*P)+M*U*j*(K*P-L*G)+M*L*(U*j*G+K)))==0
br=T*j*b*h*u+U*c*(m*i*t-T*b)
assert expand(T*i*U*(U*j*N+g*W*c*L)-g*L*br-
              T*j*(U**2*i*N-b*L*h*g*u)-g*L*U*c*(T*i*W-m*i*t+T*b))==0
assert expand(br.subs({m:0,h:0})+U*c*T*b)==0
print('Path substitution, modular combination and odd term passed')
e,r,d,v,D,p,s,n,f=symbols('e r d v D p s n f')
E=e+r-p-D-d-s
assert expand(E+2*(r+d)+n-(1-s-D-p-d)-(e+3*r+2*d+n-1))==0
assert expand(2*e+2*r+d-2*f-(e+3*r+2*d+e-r-d-v-D-f)-(v+D-f))==0
assert expand(3*e+r-4*f-(2*e+2*r+d-2*f)-(e-r-d-2*f))==0
assert expand(3*e-8*R(1,7)+3*r/7-(3*e+r-4*f)-4*(7*f-2-r)/7)==0
assert expand(7*e-4-9*r-7*(e-r-2*f)-2*(7*f-2-r))==0
assert expand(3*e-R(8,7)+3*(7*e-4)/63-(10*e/3-R(4,3)))==0
assert (1+R(3,5))/16==R(1,10) and (1+R(7,10))/16==R(17,160)
assert R(3,10)/16==R(3,160)
print('Height margins, 7/10 threshold and rescaling passed')
assert expand(r+d+e-s-D-f-(1-s-D-p-d)-(e+r+2*d+p-f-1))==0
assert expand(E-(e-s-D-f-v-d)-(r+v+f-p))==0
assert expand((e-s-D-f-v-d).subs(s,r+d+v)-(e-r-2*d-2*v-2*f)-(f-D))==0
assert expand(2*e+r-2*f-(e+2*r+2*d+v)-(e-r-2*d-2*v-2*f)-v)==0
assert expand(2*e+5*(7*e-4)/63-R(4,7)-(23*e-8)/9)==0
assert (1+R(17,23))/16==R(5,46)
assert R(2,9)<R(6,23) and R(6,23)/16==R(3,184)
print('Reduced modulus margins, 17/23 threshold and short input bound passed')
