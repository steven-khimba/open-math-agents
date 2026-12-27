"""Formal calculations only. The path structure and limiting hypotheses are assumed."""
from sympy import symbols, cancel, expand, series, Rational, diff
a,b,h,v,k,c,s,d0,d1,d2,t,y=symbols('a b h v k c s d0 d1 d2 t y')
I=1/t
A=h*(I+a)
V=v*(I+b)
C=h*v*(I+a+b)
assert cancel(A*V-I*C-h*v*a*b)==0
P=c+s*A*V
H=d0+P*(d1+d2/A)
F=k*H/(I*A)
D0,D1,D2,D3=d0+c*d1,s*d1,s*d2,c*d2
assert cancel(F-k/I*(D1*V+(D0+D2*V)/A+D3/A**2))==0
Y=k*D1*v+h*v*k*(D1*v*b+D2*v/h)/C
coeff=expand(series(Y-F,t,0,3).removeO())
assert cancel(coeff+k*((a+b)*D1*v*b+D0/h+2*b*D2*v/h)*t**2)==0
print('Affine product, retained sum and signed second coefficient passed')
x,u,w,z=symbols('x u w z')
p=c+s*(x*(u*x+w)+z)
assert diff(p,x,2)==2*s*u
assert expand(diff(p**9+y,x)-9*p**8*diff(p,x))==0
print('Quadratic derivative obstruction passed')
B,T,L,e,r,R,q=symbols('B T L e r R q')
Bs=(L*q*(B+r)+R)/(T*x)
assert cancel(Bs*(e/y+q*r)/q-L*e*B/(T*x*y)-Bs*r-L*e*r/(T*x*y)-R*e/(T*x*y*q))==0
assert -4 < 2-Rational(9,2) <= 2-4 == -2
print('Tail identity and strict error margins passed')
