"""Interval arithmetic and elimination under the draft's limiting assumptions."""
from sympy import symbols, expand, Rational
a,b,s,S,j,h,q,r,u,v,z,f,g=symbols('a b s S j h q r u v z f g')
w=1-a
ell=a-b
p=1-b+s
t=a-q
e=1+a-p-j-t
L=j+t+2+w-f
for value,expected in [(L,4-f-p),(p+t-g-ell-1,b-j-g),(p+j-z-1,a-t-z),(p+t-2-ell,b-1-j)]:
    assert expand(value+e-expected)==0
n=s-q-h
assert expand((L-n+1).subs({j:1-p,f:4,h:0})-(2-2*p-b))==0
assert expand((L-n+1).subs(f,4+j+h-s))==0
assert expand(1-b+S+4+j+h-s+j+1+h+2-8-(S+2*j+2*h-s-b))==0
D=S-s+j+h-s+r
assert expand(u+n+s+D+1-u-p-(S-s+j+b+r-q))==0
assert expand(n+u+s+D-(S+j+u+r-q))==0
print('Shared denominator, exceptional comparison, output and clearing margins passed')
T,m,I,H,Q,C,E,B,D,K,F,A,U,Z,i,M=symbols('T m I H Q C E B D K F A U Z i M')
eq1=C*E*B*D*U-K*M*F
eq2=E*(C*B*D*T-K*m)-B*Q*(K*m*Z-C*E*D*i*I*(H/Q))
assert expand(eq2-A*m*eq1-C*E*B*D*(T+i*I*H-m*A*U)-K*m*(A*M*F-E-B*Q*Z))==0
print('Reduction by the common prefix passed')
limit=Rational(4,11)
assert 2*(3*limit-1)+limit/2==limit
assert 5*limit<2 and limit/2+3*limit-1<Rational(1,2)
assert (1-limit)/16==Rational(7,176)
print('Strict window, half cut and original scaling passed')
