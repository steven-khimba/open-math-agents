"""Rational certificates for DualWindow.md. All logarithms natural."""
from fractions import Fraction as F

def log_interval(v):
    assert 1 <= v <= 2
    z=(v-1)/(v+1)
    lo=sum(2*z**(2*i+1)/(2*i+1) for i in range(18))
    return lo,lo+2*z**37/(37*(1-z*z))

def lower(a,b,A,B,end):
    # Integral of (1+4(t/end)^5)/5 * (A-B/t) dt/t
    return (A*log_interval(b/a)[0]+B*(1/b-1/a)
            +(4*A*(b**5-a**5)/5-B*(b**4-a**4))/end**5)/5

def gap(b):
    return (lower(F(8,5),F(2),F(497,200),F(397,100),b)
            +lower(F(2),b,F(1),F(1),b)-log_interval(b/2)[1])

for b,loss in [(F(2),F(443,10000)),(F(213,100),F(13,10000)),
               (F(1067,500),F(1,10000))]:
    g=gap(b)
    print(float(b),float(g),'vs',float(loss))
    assert g>loss
    for i in range(1001):
        u=1+(b-1)*i/1000
        w=(1+4*(u/b)**5)/5
        charge=4*u*((1/u-1/b)+(b**4-u**4)/b**5)/5
        assert w+charge==1
print('All integral bounds and 3003 dual weight identities passed.')


# Exact finite partition of first-copy factors q>=T. Charge p if
# absent/repeated, else q if absent/repeated, else the one allowed edge.
from math import prod
from collections import Counter

count=0
for T,x in [(3,29),(5,47),(7,53),(11,61)]:
    primes=[p for p in range(T,x+1) if all(p%d for d in range(2,p))]
    edges=[(p,q) for p in primes for q in primes if (p+1)%q==0]
    target=prod(q for p,q in edges)
    for mask in range(1<<len(primes)):
        D={p for i,p in enumerate(primes) if mask>>i&1}
        both=Counter(q for p,q in edges if p not in D and q not in D)
        if max(both.values(),default=0)>1:
            continue
        charge=prod(p+1 for p in D)*prod(q for p,q in edges if q in D)*prod(both)
        assert charge%target==0
        count+=1
print(count,'admissible finite first-copy partitions passed')
