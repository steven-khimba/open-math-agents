"""Exact algebra and illustrative polynomial checks, no simulated UPN claims."""
from sympy import symbols, cancel, expand, Poly, Rational, div
from random import Random
Y,L,T,T0,B,m,i,R,W,N=symbols('Y L T T0 B m i R W N')
R0=(i*T+B*L)/T0
N0=(m*L-T0)/i
W0=(m*R0-B)/i
assert cancel(W0*L-R0*N0-T)==0
assert cancel(T0*W0-m*T-B*N0)==0
assert cancel(R0.subs(L,0)-i*T/T0)==0
assert cancel(N0.subs(L,0)+T0/i)==0
assert cancel(W0.subs(L,T0/m)-m*T/T0)==0
l0=(B*T0-m*i*T)/(m*B)
assert cancel(W0.subs(L,l0))==0
assert cancel(R0.subs(L,l0)-B/m)==0
assert cancel(N0.subs(L,l0)+m*T/B)==0
print("Matched path identities passed")
C,D=symbols('C D')
z=(m*T+D*B)/T0
r=(i*T+C*B)/T0
for expr in [C*z-D*r-T,i*z+B-m*r]:
    assert cancel(expr.subs(T0,C*m-D*i))==0
print("Higher layer identities passed")
rng=Random(105270)
def odd():return rng.randrange(1,20,2)
def v2(v):
    num,den=map(int,Rational(v).as_numer_denom())
    assert num
    return (num & -num).bit_length()-(den & -den).bit_length()
for trial in range(120):
    z0=(2*odd()*Y-odd())/odd()
    inp=Y*(2*odd()*Y-odd())/odd()
    for step in range(4):
        # Include denominators divisible by 2 in higher incoming coefficients.
        z0=expand((2*odd()*z0*odd()+inp*Rational(odd(),2**step))/odd())
        assert v2(z0.subs(Y,0))>0
        inp=expand(inp*(odd()*Y+odd())/(2*odd()))
    Z=Poly(z0,Y,domain='QQ')
    n=rng.choice([4,8,16])
    F=Poly(odd()*Y**(n+1)-2*odd()*Y+odd(),Y,domain='QQ')
    if v2(z0.subs(Y,odd()))==0:
        assert not F.rem(Z).is_zero
print("120 constant term propagation checks passed")
count=0
for a in range(1,40,2):
    for b in range(2,42,2):
        Z=Poly(a*Y+b,Y,domain='QQ')
        F=Poly(Y**5-6*Y+5,Y,domain='QQ')
        assert not F.rem(Z).is_zero
        count+=1
print(count,"odd evaluation and even constant exclusions passed")
