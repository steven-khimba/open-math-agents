"""Exact algebra and linear implications for Common130."""
from sympy import symbols, cancel
t,T,P,Q,I,r,K,Y,delta,P0,M=symbols('t T P Q I r K Y delta P0 M')
am=(t+P*Q*I)/M
Z=(t*r-I*T)/(I*M*am)
Ybar=Y+delta/P
D=am*P0*(Q*I**2*(K+T*Ybar)*P/r*Z-t*(K+T*Y))
correction=P0*t*T*delta*am/P
assert cancel(D-correction+P0*(K+T*Ybar)/M*(t**2+T*P*Q*I**2/r))==0
assert cancel(t/Z-P*Q*I**2/r-(t**2*I*r+P*Q*I**3*T)/(r*(t*r-I*T)))==0
print("Exact transfer and reciprocal subtraction passed")
from z3 import Reals, Solver, sat, unsat, Or, And
e,p,s,w,q,d,c,u,v=Reals("e p s w q d c u v")
base=[x>=0 for x in (p,s,w,q,c,u,v)]+[p+s+w+q==e,e>1,2*e<3,
    Or(p>=1,s>=1,w>=1,q>=1),4*w+2*q>=4,d>=4,
    8-d+2*e+p>=8-e+p,c<=d-4,u<=2]
def prove(label,goal):
    test=Solver()
    test.add(*base)
    assert test.check()==sat
    test.add(~goal)
    assert test.check()==unsat,label
    print(label)
prove('Return is short',w>=1)
prove('Correction strictly dominates',And(p-8<e-d,p-d<e-d,p+q-4<e-d,e-d<0))
prove('Truncation error below integer scale',And(c+p+w-2<0,c+e-d<0))
base += [c+e-d+u+w>=0]
prove('Retained mass and final separation',And(u>=4-e-w,
      2-u+c+e-d+u+w<1+v,c+p+w-1-v<1+v))
