"""Algebra only. The physical and limiting hypotheses are not checked here."""
from sympy import symbols, expand, cancel, diff
m,i,T,B,t,N=symbols('m i T B t N',positive=True)
W=(m*T+B*N)/t
L=(t+i*N)/m
R=(i*W+B)/m
assert cancel(W*L-R*N-T)==0
assert cancel(t*R-i*T-B*L)==0
assert cancel(R.subs(N,-m*T/B)-B/m)==0
print('Affine match and two intercepts passed')
w=symbols('w',positive=True)
n=8/w+1
h=26/w+1
assert expand(n*(26+w)-h*(8+w))==0
assert expand(h-n)==18/w
x,a,b,c,d,k=symbols('x a b c d k', positive=True)
u=a*x+b
P=c*u**k-d
assert cancel(u*diff(P,x)-a*k*P)==a*k*d
assert cancel(x/(a*x-b)-1/a-b/(a*(a*x-b)))==0
print('Power balance, squarefree certificate and sign gap passed')
# Constant evaluation after clearing a shared odd denominator.
# b0, v0 and s0 stand for numerators after odd denominators are cleared.
for b0 in (0,1):
    for s0 in (0,1):
        for v0 in (0,2):
            assert (b0*v0*s0-1)%2==1
print('Constant-term parity obstruction passed')
