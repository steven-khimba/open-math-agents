"""Exact eliminations and linear margins in Offset96. Path limits are assumed."""
from sympy import symbols, expand, cancel
A,H,X,I,J,R,m,i,B,C,D,g,L,T,U,V,n,b,h,q,Y,N=symbols('A H X I J R m i B C D g L T U V n b h q Y N')
delta,lam=symbols('delta lam')
assert expand((delta*m*H-g*J*i)*X-lam*m*C-g*J*B-
              m*(delta*H*X-lam*C-g*J*R)-g*J*(m*R-i*X-B))==0
first=L*m*T-g*J*B*U
second=lam*m*U-L*B*V*J
path=U*X-m*T-B*V*J*C
assert expand(first-C*second-U*(L*X-lam*m*C-g*J*B)+L*path)==0
assert expand(second*m*T+first*B*V*J-U*(lam*m**2*T-g*V*J**2*B**2))==0
print('Lower path and square identity passed')
eta=N*A*C*Y-b*C*(I*h+q*N)
res=B*V*J*(eta-b*n*h)-b*q*N*m*T
assert expand(res-B*V*J*(N*A*(C*Y)-b*h*(I*C+n))+b*q*N*(U*X-path))==0
print('Second offset residue passed')
a,u=symbols('a u')
w=1+a
assert expand(4-3*w-(1-3*a))==0
assert expand(4-w-(1-3*a)-2*w)==0
assert expand(1-a-(a+u)-(1-3*a)-(a-u))==0
assert expand(1-(1-3*a+a)-2*a)==0
print('Departure, prefix and strict separation margins passed')
