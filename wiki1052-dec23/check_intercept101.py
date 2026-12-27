"""Algebra and height margins only, conditional on the path estimates."""
from sympy import symbols, cancel, expand, Rational
m,i,T,F,B,N,I,H,A,U,Q,X,Y,Z,C,e=symbols('m i T F B N I H A U Q X Y Z C e')
c2=m*T/F
c4=i*T/F
assert cancel(c2-c4*X/Y-c2*B/(m*Y)-c2*(m*Y-i*X-B)/(m*Y))==0
assert cancel(X*(c2*(e+C)/X-c4*C/Y)-c2*e-c2*B*C/(m*Y)-c2*C*(m*Y-i*X-B)/(m*Y))==0
print('Intercept cancellation passed')
rho,b,M,P,D,G,k,J,R,K,S,v=symbols('rho b M P D G k J R K S v')
L=A*M*Q*(A*G/(b*Q))*(rho*P/(A*D))
assert cancel(L-rho*M*A*G*P/(b*D))==0
assert cancel(L.subs(D,J*K*R*P*N*Y)*X-rho*M*G/(b*K*J*R*U)*(X/N)*(A*U/Y))==0
print('Leading long tail and departure cancellation passed')
eta=k*D*(F+i*I*H)/m-b*S*v*H
assert expand(eta-k*D*F/m-H*(k*D*i*I/m-b*v*S))==0
print('Common prefix reduction passed')
r=Rational(1,3)
for j in [0,r/2]:
    assert 2*r+j+r+2-(4+j)==-1
    assert -1-r+j < -1
    assert -1+j+r <= -Rational(1,2)
    assert j<r
print('Signed error and denominator margins passed')
