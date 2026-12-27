"""Symbolic and finite checks. No simulated system is claimed to be a UPN."""
from sympy import symbols, cancel
from random import Random
from math import gcd
P,Q,I,T,Tp,S,m,a,lam,k=symbols('P Q I T Tp S m a lam k',positive=True)
B=S/m
h=I*T/Tp
v=1+P*Q*I/Tp
r=h+v*B
y=a*lam*(r**2-h*B)/P
z=m*(r-B)/I
lC=v*Tp/(a*m)
K=a*lam*T/(m*k*Tp**3)
U,V=Tp*S,m*I*T
norm=U**2+U*V+V**2
G=S/I
c=m*T/Tp
assert cancel(y-a*lam*(Q*I/Tp)*B*(r+h+B)-a*lam*norm/(P*(m*Tp)**2))==0
assert cancel(a*lam*h*B/(k*norm)-K*G/(G**2+c*G+c**2))==0
assert cancel(lC*y*z-Q*lam*r**3-lam*T/P*(h**2+v*B*(h+B)))==0
print("Norm, rational map and common-segment identities verified symbolically")
rng=Random(105265)
for _ in range(5000):
    A,D,B,J,M,d,c,K=[rng.randint(1,100) for _ in range(8)]
    def psi(n,q):
        return A*(n*n+c*n*q+c*c*q*q)-K*D*n*q
    assert (psi(B*M+d,J*M)-A*d*d)%M==0
    assert gcd(A*A+A*D+D*D,A*D)==1 or gcd(A,D)>1
print("5000 quadratic congruences and primitive norm gcd checks passed")
# Check the affine leg reduction and obstruction for distinct roots.
from sympy import diff, factor
rho,sigma,delta,eps,L,beta=symbols('rho sigma delta eps L beta',positive=True)
K=T*I*lam/Tp
rho=K*sigma
a0=(delta*m-beta)/(K*eps)
R=rho*a0+delta
S=sigma*m+eps
assert cancel(m*R-K*a0*S-beta)==0
Q=(L*a0*m-Tp)/(P*I)
assert cancel(Q.subs(m,0)+Tp/(P*I))==0
x,y,A,D=symbols('x y A D')
f=(m-x)**7-A*(m-y)**7-D
assert cancel(diff(f,m).subs(m,y)-7*(y-x)**6)==0
print("Affine-offset and distinct-root identities verified symbolically")
# Check strict opposite signs whenever the prefix is below the exact map.
count=0
for _ in range(5000):
    B,J,M,d,c,K=[rng.randint(1,60) for _ in range(6)]
    n,q=B*M+d,J*M
    A=K*n*q
    D=n*n+c*n*q+c*c*q*q+1
    val=A*(n*n+c*n*q+c*c*q*q)-K*D*n*q
    assert val<0<A*d*d
    assert (val-A*d*d)%M==0 and A*d*d-val>=M
    count+=1
print(count,'opposite-sign separation checks passed')
