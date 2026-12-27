"""Exact identities and closed-polytope checks for Floor75."""
import sympy as s
from fractions import Fraction as F
T,I,L,M,a,m,R,S,P,Q,H,e=s.symbols('T I L M a m R S P Q H e')
U=M*a*m-P*Q*I
r=(I*T+M*a*S)/U
J=T*I*L*r-M*m*R
K=(r*J+M*S*R)/(I*P)
assert s.cancel((U*R/a-T*I*L*S/m)*M*a*m-I**2*T**2*L+U*J)==0
assert s.cancel((J+U*R/a)*r-I*P*K-I*T*R/a)==0
assert s.cancel((J+U*H).subs(R,a*H+e*P)-T*I*L*r+P*(Q*I*H+M*m*e))==0
print("Reverse comparison, common offset and divisibility identities passed")
# Minimise h with f>=1/4, p<=h, j<=1/8, g>=1/8
# and one of the three separation alternatives. Check all corners
# for p,j at fixed h, where right minus left is monotone.
for h in [F(1,16),F(1,32)]:
    p,j=h,F(1,8)
    deficits=(F(1,4)-j-h,F(1,8)-p-h,F(1,2)-p-j-h)
    assert min(deficits)==F(1,8)-2*h
    print("At h =",h,"worst separation margins",*[str(x) for x in deficits])
