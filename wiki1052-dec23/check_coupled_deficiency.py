"""Symbolic identities from CoupledDeficiency, without asymptotic claims."""
from sympy import cancel, symbols, Rational

p,k,P,j,A,u,v,t = symbols("p k P j A u v t", positive=True)
B = k*P
rho = B/u
q0,q1 = 2*k*p+1, 2*j*p+1
K,N = P*q0-A, A*j-B
H = 2*p*N+2*A-P
h3,d3 = (j*p+1)/u, (u+t*p)/v
U = v*d3/h3
c = (u**2-U)/p
C = 4*rho**2*c*(v/t)**3
T,D = P*q0*q1/H, rho*K**2/(2*A**2*N*h3)
correction = P*q0/(2*p*B)*(2*p*B/K)**2*q1/(2*j*p)*(j*p+1)/(j*p)
checks = {
    "second deficiency": H-(P*q0*q1-K*(q1+1)),
    "first comparison": K/(2*A*u*h3)-(1-(H+A)/(A*(q1+1))),
    "c": c-(j*U-t*u),
    "divisibility": j*u-t-c*h3,
    "second divisibility": j**2*U-(t*c*h3+j*c+t**2),
    "cancellation": j*(A*t-rho*U)-(N*t-rho*c),
    "binary ratio": C*d3**3/(2*p*B)**2-(1-U/u**2)*(1+u/(p*t))**3,
    "vanishing tail": A*t/(rho*U)-(1+N/B+A/(p*B))/(1+u/(p*t)),
    "ternary ratio": T/D-(1+N/B)**2*(2*p*N/H)*correction,
}
for name, difference in checks.items():
    if cancel(difference) != 0:
        raise ArithmeticError(name)
    print("verified", name)
beta = Rational(4,7)
assert 4*(2*beta-1)-beta == 0
assert (1+beta)/2 == Rational(11,14)
print("limiting coefficient", (1+beta)/2)
