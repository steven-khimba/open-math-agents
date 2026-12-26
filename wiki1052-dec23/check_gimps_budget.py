from pathlib import Path
from fractions import Fraction as F
from math import isqrt
primes=list(map(int,Path(__file__).with_name('gimps_below_84m.txt').read_text().split()))
assert len(primes)==51 and sorted(set(primes))==primes and primes[-1]==82589933
assert all(not any(p%i==0 for i in range(2,isqrt(p)+1)) for p in primes)
lower=10**6
upper=63999999999
def fits(a,i):
    return (4*i)**3<=21**3*a**2
assert not fits(upper,84000000) and fits(upper+1,84000000)
# Exact jump indices for the cutoff.
def start(i):
    return isqrt(((4*i)**3-1)//21**3)+1
points=sorted({lower}|{start(i) for i in primes if lower<=start(i)<=upper})
worst=F(0)
for a in points:
    if a>lower: assert any(fits(a,i) and not fits(a-1,i) for i in primes)
    s=sum(i+3 for i in primes if fits(a,i))
    # s + (21/4)*a^(2/3) <= a/4
    assert a>4*s and (a-4*s)**3>=21**3*a**2
    worst=max(worst,F(s,a))
print('Odd range',lower,upper,'exact intervals',len(points),'max sum(i+3)/a',worst)
# number available times cutoff <= a/2
u=36000000
for a in [u]+[a for a in points if a>=u]:
    m=sum(fits(a,i) for i in primes)
    assert (21*m)**3 <= 8*a
print('All parities range',u,upper)
# pure coefficient: 5^(1/3)(1+2*59/58)+ log2(a)/a^(2/3)
assert F(171,100)**3>=5 and F(171,100)*(1+2*F(59,58))+F(20,10000)<F(21,4)
# charged coefficient: 5^(1/4)(1+3*22/21)+ log2(a)/a^(3/4)
assert F(3,2)**4>=5 and F(3,2)*(1+3*F(22,21))+F(20,30000)<F(13,2)
assert 5*58**3<=lower and 5*21**4<=lower
print('Coefficient checks passed')
