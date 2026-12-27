"""Exact algebra and finite transition checks for Cascade68."""
from sympy import symbols, cancel
from fractions import Fraction
from random import Random
A,T,Tp,Q,m,V,I,lam,E,a,delta=symbols('A T Tp Q m V I lam E a delta',positive=True)
M=(Tp+V*I)/(a*m)
X=E/V
r=lam*E**3
F=lam*E**2
P=V/Q
R=(a*T*F-A)/V
Y=(R/a-delta)/V
K=(A*r-T*R)/(a*P)
J=K/M
L=m*(Tp*r-I*T)/(I*(Tp+V*I))
assert cancel(Y+delta/V+A/(a*V**2)-T*lam*X**2)==0
Z=J+T*Q*(Y+delta/V)/M
assert cancel(Z-A*Q*m*r/(V*(Tp+V*I)))==0
assert cancel(Z**2/L-A**2*Q**2*m*lam/Tp*X**3*(V*I/(Tp+V*I))*(Tp*r/(Tp*r-I*T)))==0
print("Three exact path and ratio identities passed")
rng=Random(105268)
for _ in range(5000):
    N,B,W,e,D,D0,h,H=[rng.randrange(1,1000) for i in range(8)]
    value=h*N*(B*W+e)**2-H*D*(D0*W)**2
    assert (value-h*N*e**2)%W==0
    assert not (-W<value<0 and h*N*e**2<W and abs(value)+h*N*e**2<W)
print("5000 extension congruences passed")
count=0
for i in range(1,101):
    for j in range(1,50):
        p,q=Fraction(i,100),Fraction(j,100)
        if p+q>1: continue
        for f in (2,4,8):
            for g in (1,2,4):
                if p+2*q<min(p+f,q+g):continue
                assert g==1 and p+q==1
                assert p+2*(q+1)-min(p+f,q+3)<1
                count+=1
print(count,"admissible rational transition tests passed")
n,i,B,C1,M1,sigma,K0,h=symbols('n i B C1 M1 sigma K0 h',positive=True)
W=(n*Tp+B*I)/C1
V0=(i*W+B)/n
assert cancel(V0/I-i*B/(n*C1)-i*Tp/(C1*I)-B/(n*I))==0
assert cancel((T*lam*X**2)*(A*Q*m*lam*X**3*V/I)-A*Q*m*T*(lam**2*X**5)*V/I)==0
assert cancel((A*(V*r+T)-a*(T**2*F+V**2*K/Q)))==0
W0=W.subs(I,(n*a*M1*m-C1)/i)
left=T*Q*A*n**2+T*sigma*B**2+T*Q*a*delta*B*n+a*B**2*K0-h*W0
right=T*sigma/a+K0-n/B*(h*M1*m/(i*C1)-T*Q*delta)-(h*(n*Tp/C1-B/i)-T*Q*A*n**2)/(a*B**2)
assert cancel(left/(a*B**2)-right)==0
print("Trace elimination and proportional approximation identities passed")
D,kappa,W2,L2,H0=symbols('D kappa W2 L2 H0')
A2=(D*W2+kappa*P)/I
H2=(Tp+P*I*L2)/W2
assert cancel(I*(H2*A2-D*P*L2)-D*Tp-H2*kappa*P)==0
print("Eighth endpoint elimination passed")
a0,a1,R0,R1,P0,P1,j=symbols('a0 a1 R0 R1 P0 P1 j')
D0=Tp*R1-a1*j
assert cancel(Tp*(a0*R1+P1*R0)-a0*a1*j-a0*D0-(Tp*R0/P0)*(P0*P1))==0
print("Long-leg prefix identity passed")
from itertools import product
for n0 in range(1,17):
    # Residual multiplier budget 3t, in units of t/n0.
    possible=set()
    for k0 in (2,3):
        for sizes in product(range(n0,2*n0+1),repeat=k0):
            if sum(sizes)!=3*n0 or max(sizes)<2*n0:continue
            possible.add(tuple(sorted(sizes)))
    assert possible=={(n0,2*n0)}
print("16 residual output grids give exactly t and 2t")
