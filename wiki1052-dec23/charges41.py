"""Numerical margins for the short prime-power tails and the size bound."""
from math import exp,sqrt,prod
from fractions import Fraction as F
from sympy import factorint
B=10**11
L=12
d=.5
A=1+L/4
total=L+exp(-.75*L)/.75+288/((1-2e-8)*L)+exp(-d*L)*(A*A/d+A/(2*d*d)+1/(8*d**3))
print('sieve',total)
assert total<40
def bound(D):
    Y=(B*B/D)**(1/3)
    Z=(B*B/D)**(1/5)
    cub=1.001/sqrt(D)*(Y**(-1.5)+1/(3*sqrt(Y)))
    high=2.002*Z/B+2.002/sqrt(D)*(Z**(-2.5)+2/3*Z**(-1.5))
    print('D, cubes, higher',D,cub,high)
    return cub+high+3/B
loss=bound(2)+bound(4)+200e-8+5e-6
print('loss',loss,'remaining',.00512656-loss)
assert .00512656-loss>.005
assert 2**3654<10**1100 and 753292885*3454-100>26000000000*100
for n in [6,60,90,87360,146361946186458562560000]:
    f=factorint(n)
    a=f[2]
    if a%2:continue
    Y=2**a+1
    U=n//(2**a*Y)
    V=factorint(U)
    S={p for p in V if f[p]==1 and (p+1)&p==0}
    g=sum(set(factorint((p**e+1)//2))<=S for p,e in f.items() if p!=2 and p not in V)
    R=prod(F(p,2)**v/((p**f[p]+1)&-(p**f[p]+1)) for p,v in V.items() if p not in S)
    print('n, g, lower ratio',n,g,R)
    assert F(n*2**g,8**a)>=R
