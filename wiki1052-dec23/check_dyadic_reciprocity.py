"""Exact controls for DyadicReciprocity.md."""
from fractions import Fraction as Q
from math import prod, isqrt, factorial
if not __debug__: raise RuntimeError('Assertions required')
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
factors=[[3],[5],[17],[257],[65537],[641,6700417]]
for i,fs in enumerate(factors):
    assert prod(fs)==2**(2**i)+1 and all(map(prime,fs))
assert pow(3,2,5)==4 and pow(3,8,17)==16
def R(p):return Q(p*(p+1),p*p+1)
assert max(R(5),R(17))<R(3)
initial=Q(12,1)/Q(314,100)**2*prod(R(p) for p in (3,7,31,127,257,65537,641,6700417))
tail=Q(1,512)
for i in range(6,16):
    step=2**(i+2)
    js=[j for j in range(1,10001) if pow(2,2**i,j*step+1)==j*step]
    tail+=sum(Q(1,j*step+1) for j in js)+Q(2**i,10000*step)
    print(i,js)
tail+=Q(1+17*Q(7,10),2**17)
assert sum(Q(7,10)**i/factorial(i) for i in range(6))>2
print('initial bound',float(initial),'log tail',float(tail))
for a,c in [(4,Q(1,12)),(6,Q(1,8)),(7,Q(7,50))]:
    x=tail+c
    bound=initial*(1+x+x*x/(2*(1-x/3)))
    print(a,c,float(bound),float(Q(2*2**a,2**a+1)))
    assert bound<Q(2*2**a,2**a+1)
x=tail+Q(1,300)
bound=initial*R(5)*(1+x+x*x/(2*(1-x/3)))
print('after removing one prime',float(bound),float(Q(256,129)))
assert bound<Q(256,129)
