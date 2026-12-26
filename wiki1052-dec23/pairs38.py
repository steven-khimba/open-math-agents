from math import isqrt,log
B=10**9
N=(B-1)//48
a=bytearray(b'\1')*(N+1)
for p in range(5,isqrt(2*B)+1,2):
    if p%3==0: continue
    for m in (48,96):
        i=(-pow(m,-1,p))%p
        if m*i+1==p:i+=p
        a[i::p]=bytes((N-i)//p+1)
print(sum(a[1:]),sum(1/(48*i) for i in range(1,N+1) if a[i]))
from math import exp,pi
from fractions import Fraction as F
Q=10**14
S=sum((Q+48*i-1)//(48*i) for i in range(1,N+1) if a[i])
assert S<Q*29//1000
Z=20000
g=[F(1)]*(Z+1)
for p in range(2,Z+1):
    if g[p]!=1:continue
    for i in range(p,Z+1,p):
        if p<5 or i%(p*p)==0:g[i]=0
        else:g[i]*=F(2,p-2)
lo=[int(x*Q) for x in g]
G=sum(lo[1:])
A=sum(d*sum(x+1 for x in lo[d::d]) for d in range(1,Z+1))
D=F(Q,48*G)
E=F(A,G)**2
print(S,Q,float(D),float(E))
assert D<F(1762,10**6) and E<10451000
L=40
c=.38
d=1-2*c
u=1+c*L
tail=exp((c-1)*L)/(1-c)+.375/(c*c*L)+.18**2*exp(-d*L)*(u*u/d+2*u*c/d**2+2*c*c/d**3)
# Integrate the count of all r>B, including those earlier than exp(L)
cost=.029+B/(B-1)*(.001762*(L-log(B))+10451000/B+tail)
print(tail,cost)
assert cost<.142
squares=4/224*(pi*pi/6-1-1/4-1/9)
powers=625/624*(3**-7+2.5*(5**-8+7**-4+7**-3/3))
print(squares,powers)
