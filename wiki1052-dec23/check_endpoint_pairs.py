"""Upper enclosures using integer arithmetic, with explicit overflow checks."""
import numpy as np
from math import prod
from fractions import Fraction as F
if not __debug__: raise RuntimeError('Enable assertions')
C=10**8
c=F(10001,10000)
assert c**10000>2
def up(a,x):
    assert 0<=a<=C and 0<=x.min() and a*int(x.max())+C<2**62
    return (a*x+C-1)//C
def maps(M,y,b):
    w=(C*c**b.bit_length()/b).__ceil__()
    assert w<=51*C//100
    ps=[]
    z=b
    for _ in range(5):
        ps.append((w,(y*z)%M))
        w=(w*w+C-1)//C
        z=z*z%M
    return ps
def geometric(v,ps):
    upper=int(v.max())
    for w,idx in ps:
        v=v+up(w,v[idx])
    # sum of powers from 32 onwards is <=(.51)^32/(1-.51)<1/C.
    assert F(51,100)**32*100*C<49
    return v+(upper+C-1)//C
def check(primes,bases,k):
    M=prod(primes)
    y=np.arange(M,dtype=np.int64)
    states=np.gcd(y,M)==1
    ops=[maps(M,y,b) for b in [2]+list(bases)]
    # At most k further primes larger than the last sieving prime.
    bigger=[t for t in (3,5,7,11,13,17,19,23,29,31,37,41,43) if t>primes[-1]][:k]
    assert len(bigger)==k
    extra=(C*(F(1001,1000)*prod(1/(1-c**t.bit_length()/t) for t in bigger)-1)).__ceil__()
    w=(C*c/2).__ceil__()
    v=C*states
    for j in range(1,51):
        v=v[y-1]
        for op in ops:v=geometric(v,op)
        v=up(w,v[(2*y)%M])*states
        v=v+((extra*int(v.max())+C-1)//C)*states
        if v.max()<C:
            print(bases,k,M,j,v.max(),flush=True)
            return True
        if v.max()>10*C:break
    return False
def verify(primes,bases,k):
    if check(primes,bases,k):return
    assert len(primes)<6,(primes,bases,k)
    t=(3,5,7,11,13,17)[len(primes)]
    if k:verify(primes+[t],bases+[t],k-1)
    verify(primes+[t],bases,k)
for b in ([],[3],[5],[3,5]):
    verify([3,5],b,5-len(b))
print('All sets of at most five odd primes covered')
