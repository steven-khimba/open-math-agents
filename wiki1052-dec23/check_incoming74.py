"""Exact symbolic checks for the local expansions, independent of cut arguments."""
from sympy import symbols, expand, cancel, Poly, diff
t,d,a=symbols('t d a')
y=t+d*(d-1)*t**3+d*(d-1)**2*t**4
def order(expr, n):
    num,den=cancel(expr).as_numer_denom()
    assert den.subs(t,0)!=0
    assert all(Poly(num,t).nth(i)==0 for i in range(n))
order(y-d*y**2/(1+y)-t/(1+d*t),5)
order((y-t)*(1-(d-1)*t)-d*(d-1)*t**3,5)
A,B,C=a-1,a/2+d,a*d*(d-1)-d**2
order(a*(y+y**2/2)-t/(1+d*t)-A*t-B*t**2-C*t**3,4)
assert expand(4*(A*C-B**2)-a*(a*(4*d**2-4*d-1)-8*d**2))==0
order(A*t/(1-B*t/A)-A*t-B*t**2-B**2*t**3/A,4)
order(B*t**2/(1-(d-1)*t)-B*t**2-B*(d-1)*t**3,4)
print("Fourth-order inversion, normalised ascent and both reciprocal comparisons passed")
i,m,b,E,N,T=symbols('i m b E N T')
r=(i*b+E)/m
V=(N*r+T)/b
T0=V*m-N*i
assert cancel(T0*b-m*T-N*E)==0
print("Complementary boundary identity passed")
