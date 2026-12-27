"""Conditional calculations for Shared107, independent of the path limit arguments."""
from sympy import symbols, expand, diff, Rational, Poly
h,l,u,ell=symbols('h l u ell')
a=Rational(1,2)+h
w=1-a
k=w+ell
I,K,A,D,E,G,c,g,d=symbols('I K A D E G c g d')
expr=g*(I*K-c)+d*I**2
res=g*D*E*K+g*c*D**2-d*E**2
assert expand(D**2*expr+res-(D*I+E)*(g*D*K+d*(D*I-E)))==0
for slope,intercept,den in [(ell,ell-h,0),(h,0,h-ell)]:
    V=slope+intercept+a+u-k
    assert expand(V-intercept-den-2*h-u)==0
    assert expand(slope+intercept+a+u-2*slope-u)==Rational(1,2)
    assert expand(slope+intercept+a+u-2*intercept-2*h-u)==Rational(1,2)
print('Slope clearing and affine coefficient heights passed')
assert expand(13*h-(4*(u+2*h-ell)+l+2*h-u-2*ell)-(3*(h-ell-u-l)+2*l+9*ell))==0
assert 36*3+9==117 and 18*(2+4)+9*2==126
assert 18*2+126+10==172
print('Shared denominator bounds passed')
z=symbols('z')
p=sum(t*z**i for i,t in enumerate(symbols('p:5')))
q=sum(t*z**i for i,t in enumerate(symbols('q:3')))
P=diff(p,z)
Q=diff(q,z)
W=(17*Q*p-8*P*q)*Q*P+(diff(Q,z)*P-diff(P,z)*Q)*q*p
assert Poly(W,z).degree()==8
assert expand(W-((17*Q**2+q*diff(Q,z))*p*P-(8*P**2+p*diff(P,z))*q*Q))==0
assert 8+2==10
print('Reduced derivative determinant and degree-eight cancellation passed')
edge=Rational(1,346)
assert 172*edge==w.subs(h,edge)
assert w.subs(h,edge)/16==Rational(43,1384)
assert a.subs(h,edge)<Rational(503,1000)
print('Strict separation and rescaling passed')
