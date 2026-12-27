"""Half-scale conditional identities and strict separation margins."""
from sympy import symbols, expand, cancel, Rational
h,s,L,x,j,r,t,y,l=symbols('h s L x j r t y l')
half=Rational(1,2)
w=half-h
a=1-w
b=a-L
p=w+L+s
e=a-p-j-t
S=p+t-L-half-x
C=p+j-half-r
X=j+t+w-1-y
assert expand(S-(s+t-h-x))==0
assert expand(S-half+e-(b-1-j-x))==0
assert expand(C-half+e-(a-1-r-t))==0
assert expand(X+e+p+y)==0
assert expand(X-S+half-(j+x-s-y))==0
assert expand(l+r+p+j-half-l+t-half-r-(p+j+t-1))==0
print('Scaled errors, short relation and long return margin passed')
W,m,i,B,D,E=symbols('W m i B D E')
R=(i*W+B)/m
assert cancel(m*(D+E)-i*W*E/R-m*D-B*E/R)==0
assert expand(half-p-j-x-y-(h-L-s-j-x-y))==0
print('Intercept cancellation and remaining output budget passed')
