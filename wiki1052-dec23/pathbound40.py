"""Exact rational bounds with outward rounding for log(1+x)."""
from fractions import Fraction as F
from math import prod
from pathlib import Path
def series(x,n):
    return sum((-1)**(j+1)*x**j/j for j in range(1,n+1))
front,powers,both,single=map(int,Path(__file__).with_name('front40.log').read_text().split())
gap=series(F(1,64),12)-F(40502,10**8)-F(2*(front+powers+both)+single,2*10**16)
B=10**11
print('required cost',float(gap))
best=0
for primes,k in [([5,7,11,13,17,19,23,29,31,37,41,43,47,53],14)]:
    alpha=prod(1-F(2,p) for p in primes)/12
    beta=prod(1-F(3,p) for p in primes[:11])/12
    for i in range(53,104):
        z=F(i,100)
        def excess(c):
            x=max(0,c/z-1)
            return c*series(x,151)-z*x
        cap=excess(F(7,10))*alpha+(excess(F(104,100))-excess(F(7,10)))*beta
        # The lower endpoint integral is SUBTRACTED, use a lower approximation.
        if z<F(7,10):
            cap+=beta*F(7,10)*(F(7,10)/z-1)**152/152
        cap+=F(104,100)*(3**k+4**11+2*k)/B
        n=(gap-cap)*B/z
        if n>best:
            best=n
            choice=z
print('threshold and strict lower bound',choice,int(best))
