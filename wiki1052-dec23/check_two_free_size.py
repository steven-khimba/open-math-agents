"""Small exact checks for TwoFreeSize. All order and valuation checks use integers."""
from collections import Counter
from itertools import combinations
from math import gcd,prod
from sympy import factorint,isprime,n_order,primerange

if not __debug__:raise RuntimeError('Enable assertions')
stats=Counter()
def v2(x):return (x&-x).bit_length()-1
for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(z+1 for z in X.values())==2*n
    a=v2(n)
    Y=X[2]+1
    t={p:v2(z+1) for p,z in X.items() if p!=2}
    h={p:(X[p]+1)>>t[p] for p in t}
    S={p for p in t if Y%p==0}
    T=set(t)-S
    V=prod(X[p] for p in S)//Y
    H=prod(h[p] for p in T)
    C=sum(t[p] for p in S)
    assert V*H*Y**2*prod(X[p]+1 for p in S)*2**(3*a)==n*2**(2*a+C)*prod(X[p] for p in S)
    for p in S:
        M=gcd(X[p],Y)
        w=X[p]//M
        Q=[q for q in T if h[p]%X[q]==0]
        for k in range(min(2,len(Q))+1):
            for subset in combinations(Q,k):
                U=(X[p]+1)//prod(X[q] for q in subset)
                assert U%2==0 and M*w+1==U*prod((h[q]<<t[q])-1 for q in subset)
                stats['known folds']+=1
# Exact example with two actual Mersenne children and both t >= 9.
p=2*(2**13-1)*(2**17-1)-1
d=int(n_order(2,p))//2
assert p==2147205121 and isprime(p) and d==536801280 and pow(2,d,p)==p-1
assert all(isprime(2**i-1) for i in [13,17])
print("local pair",13,17,"p",p,"least a",d)
# Check the counting identity directly on every prime pair in the small range.
# Use prime powers, and permit composite Mersenne numbers as in SeedMass.
for i,j in combinations(primerange(3,24),2):
    z=2*(2**i-1)*(2**j-1)-1
    assert (4*(2**i-1)*(2**j-1)-1)%3==0
    if len(factorint(z))>1:continue
    order=int(n_order(2,z))
    for a in range(1,2049):
        hit=pow(2,a,z)==z-1
        assert hit==(order%2==0 and a%order==order//2)
        stats['divisibility tests']+=1
        stats['positive hits']+=hit
print(dict(stats))
