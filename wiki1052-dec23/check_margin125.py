"""Symbolic identities and height accounting only, not a proof of the cuts."""
from sympy import symbols, cancel, Rational
A,B,J,y,D,H,C,F,G,V,beta,E=symbols('A B J y D H C F G V beta E')
W=(A*y-B)/J
R=D*(H*W+F*y)-C*y*W
P=H*A+F*J
b=P*D-A*C*y
assert cancel(b*y-J*R-B*(H*D-C*y))==0
assert cancel((b*P+B*F*J*C)*y-J*P*R-B*H*b)==0
print("V then W identities passed")
P=-F*(C*y+beta)*y*A**2-G*J*(A*(C*y+beta)+C*B)
Q=H*beta*A**2
E=beta*W*V+(C*y+beta)*y*(F*W+G)/H
assert cancel((A*y-B)*(Q*V-P)-J*(H*E*A**2-G*B*(C*B+A*beta)))==0
print("W then V identity passed")
# (constant, coefficient of h) for upper heights.
# Verify bounds at both ends, sufficient by linearity.
for h in (Rational(0),Rational(1,140)):
    A,B,J=2*h,3*h,h
    W,V,y=1+2*h,2+2*h,1+h
    D,L,H,F,G=1+3*h,3*h,3*h,3*h,3*h
    E=-4+h+L+4+3*h
    C=D+max(H-1,F-1,G-3)
    assert E<=7*h and C<=6*h
    R=max(E,G+D+y)-2
    P=max(H+A,F+J)
    b=max(J+R,B+H+D,B+C+y)-1
    assert R<=7*h and b<=10*h and max(J+P+R,B+H+b)<=16*h
    b=max(E-3,D+y+max(F-2,G-3))
    assert b<=7*h
    Q=H+b+2*A
    P=max(F+max(C,b)+2*A,G+J+max(A+max(C,b),C+B))
    err=J+max(H+E+2*A,G+B+max(C+B,A+b))
    assert max(Q,P)<=14*h and err<=16*h
    div=L+max(A,B,J)+max(P,Q)
    assert div<=20*h and 10*h+6*div+3*y<4
    assert max(37*h,16*h,130*h)<1
print("Height bounds and six pseudo-division steps passed")
bound=(7-Rational(1,140))/16
assert bound==Rational(979,2240)
print("Row bound",bound,"share",2*bound)
