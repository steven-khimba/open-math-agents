"""Finite tests of ConcaveSuppliers.md, independent of any abc constant."""
from itertools import combinations_with_replacement
from math import isclose, sqrt
from random import Random

powers = (0.05, 0.125, 0.25, 0.5, 0.75, 0.95)
tested = 0
for length in range(1,8):
    for seq in combinations_with_replacement(range(1,14),length):
        z=seq[::-1]
        A=max(sum(z[:i])/(1-2**(-i)) for i in range(1,length+1))
        r=A-sum(z)
        assert r>0
        for p in powers:
            assert (2**p-1)*sum(x**p for x in z)+r**p>=A**p-1e-10
            tested+=1
for n in range(1,35):
    for p in powers:
        assert isclose((2**p-1)*sum(2**(-i*p) for i in range(1,n+1))+2**(-n*p),1)
print(tested,'fractional majorisation checks and',34*len(powers),'equality checks passed')

# Construct columns with exact totals, distribute among source trees,
# and measure a sufficient prefix allowance directly on each row.
rng=Random(1052)
for case in range(5000):
    n=rng.randrange(1,30)
    k=rng.randrange(1,16)
    p=rng.choice(powers)
    d=[rng.uniform(1,40) for _ in range(n)]
    d[0]=1
    binary=rng.randrange(2)
    H=[]
    z=[[] for _ in range(n)]
    retained=[0.0]*n
    for q in range(n):
        mult=[rng.randint(1,5000) for _ in range(rng.randint(1,k+3))]
        H.append(d[q]*sum(mult)-binary*(q==0))
        for j in sorted(mult,reverse=True)[:k]:
            s=rng.randrange(n)
            z[s].append(d[q]*(j-1))
            retained[s]+=d[q]*j
    # Positive discrepancy can be treated as extra unselected output.
    loss=[max(0,h-t) for h,t in zip(H,retained)]
    lam=2**(-rng.randrange(2,30))
    C=1
    for s,row in enumerate(z):
        prefix=0
        for i,v in enumerate(sorted(row,reverse=True),1):
            prefix+=v
            C=max(C,(prefix/(1-2**(-i))-(1+lam)*H[s])/d[s])
    gamma=(2**p-1)*k**(1-p)
    def moment(v):
        return sum(x**p for x in v)
    assert (1-gamma-lam**p)*moment(H)<=moment(loss)+(C**p+k)*moment(d)+gamma*binary+1e-8
print('5000 synthetic network inequalities passed with measured prefix allowances')
print('k=4, p=1/2 coefficient',3-2*sqrt(2))
