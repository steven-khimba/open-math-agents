"""Exact algebra and linear margins in Quarter77. No limit arguments tested."""
from sympy import symbols, cancel, expand
T,U,M,a,m,R,S,D,I,P,Q,K=symbols('T U M a m R S D I P Q K')
B=S/m
r=(I*T+M*a*S)/U
J=T*I*D/r-M*m*R
K=(r*J+M*S*R)/(I*P)
E=J+U*R/a
def check(expr):
    assert cancel(expr.subs(U,M*a*m-P*Q*I))==0
check(K/Q-B*E/U-(I*T*J/U+B*E)/(P*Q*I))
check(E-J-T*I*D/r**2*B-(I**2*T**2*D/r**2-U*J)/(M*a*m))
print("Common series product and short quadratic comparison passed")
s,t,x,w,h,p,j,f,g=symbols('s t x w h p j f g')
X=x+w
def eq(a,b):
    assert expand(a-b)==0
eq(f-X-j-t,(f-2*s)+(s-j)+(s-X-t))
eq(g-p-t,(g-s)+(X-p)+(s-X-t))
eq((p+2*s-X)-(s+t),p+(s-X-t))
eq((s-p-t)-(s-X-t),X-p)
eq(f-j-t-h-w,(f-2*s)+(s-X-t)+(s+x-h-j))
print("Separation margins and post-extension exponents passed")
A,N,alpha,beta,F,C,E0,B0=symbols('A N alpha beta F C E0 B0')
H=(alpha*A+beta)*C*(B*E/U-F/C)
N=A*C*U*(B0*E0/U-F/C)
assert cancel(H-alpha*N/U-beta*N/(U*A)-(alpha*A+beta)*C*(B*(E-E0)+E0*(B-B0))/U)==0
print("Affine extension with both tail terms passed")
