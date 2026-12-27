"""Linear margins, full factor and degree checks. Path assumptions are external."""
from sympy import symbols, expand, cancel, Rational
s,S,j,h,a,b,u,r,q,v=symbols('s S j h a b u r q v')
slack=b-(S+2*j+2*h-s)
error=S-s+j+b+r-q-1
assert expand(error-(2*b-1-j-2*h-slack-(q-r)))==0
gap=s+a-q+r-(S+j+u+r-q)
assert expand(gap-(slack+a-b+j+2*h-u))==0
assert expand(b-(3*b-1)-(1-2*b))==0
assert expand(s+(j+h-s)-(j+h))==0
print('Cleared error, full-factor margin and equality arithmetic passed')
B,Q,K,M,F,C,E,D,i,I,H,T=symbols('B Q K M F C E D i I H T')
rhs=B*Q*K*(F*M-C*E*D*i*I*H/(K*Q))
assert cancel(rhs-B*Q*(F*K*M-C*E*D*i*I*H/Q))==0
assert cancel(rhs.subs(F,C*B*D*T/K).subs(M,E*i*I*H/(B*Q*T)))==0
print('Factoring K and eliminating the coefficient passed')
half=Rational(1,2)
assert (1-half)/16==Rational(1,32)
assert 8/half+1==17 and (18+8+half)/half==53
for deg,n in [(36,17),(108,53)]:
    assert deg-2*n==2 and (2*n-1)*half<n
assert (9-3)*4==24>2
print('Exceptional return degrees, remainder separation and root count passed')
