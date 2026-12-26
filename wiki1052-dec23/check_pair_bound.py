from fractions import Fraction as F
from math import gcd,factorial
from pathlib import Path
Z=20000
Q=10**18
g=[F(1)]*(Z+1)
for p in range(2,Z+1):
    if g[p]!=1:continue
    for i in range(p,Z+1,p):
        if p<5 or i%(p*p)==0:g[i]=0
        else:g[i]*=F(2,p-2)
lo=[int(x*Q) for x in g]
G=sum(lo[1:])
A=sum(d*sum(x+1 for x in lo[d::d]) for d in range(1,Z+1))
D=F(Q,12*G)
E=F(A,G)**2
print(float(D),float(E))
def R(p):return F(p*(p+1),p*p+1)
def tail(r,h):return F(r**h,2*r**h-1)*F(1,r**(h-1)*(r-1))
def loss(r):return F(1,r*r+1)-F(1,r**3)
assert R(5)*(1+tail(3,3)/(1-tail(3,3)))<R(3)
for r in (7,31):assert 1/(1-tail(r,1))<R(r)
assert F(25,49)*F(5,4)<F(25,26)-F(1,5)
assert loss(19)-tail(19,3)>F(25,10000)
assert F(1,37)-(R(37)-1)>F(7,10000)
base=12/F(314159,100000)**2
for p in (3,7,31,127,8191,131071,524287):base*=R(p)
def expup(x):return 1+x+x*x/(2*(1-x/3))
print(float(base))
B=20_000_000_000
data=Path(__file__).with_name('large_pairs.log').read_text().split()
assert int(data[1])==B
pairs=F(int(data[7]),int(data[9]))
assert pairs<F(129,1000)
assert D<F(7045,10**6) and E<10_451_000
D=F(7045,10**6)
x=F(497,100)
assert sum(x**j/factorial(j) for j in range(21))>1+1/D
cap=pairs+F(1,2**18)-F(32,10000)+F(1,1000)
for a,extra in [(7,F(20,B)),(20,D*x+F(10451000,B))]:
    t=cap+extra
    assert 0<t<1
    print(a,float(base*expup(t)),float(F(2*2**a,2**a+1)))
    assert base*expup(t)<F(2*2**a,2**a+1)
