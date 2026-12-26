"""Finite controls for the box count, periods and order incidence."""
from itertools import combinations
from math import gcd
from collections import Counter
from sympy import n_order, primerange, isprime
if not __debug__:raise RuntimeError('Assertions required')
counts=Counter()
for m in list(range(5,501,2))+[1025,2049,4095,8191,16385]:
    L=max(1,(m.bit_length()-1)//2)
    assert 2*4**(L-1)<m
    d=int(n_order(2,m))
    assert d>=L
    # Inverse powers solve 2^-i + 2^-j = 1. Include the diagonal.
    idx={pow(2,-i,m):i for i in range(d)}
    boxes=Counter()
    for x,i in idx.items():
        j=idx.get((1-x)%m)
        if j is None:continue
        for b in ((j-i)%d,(j-i)%d+d):
            assert pow(2,i+b,m)==(pow(2,b,m)+1)%m
            boxes[i//L,(i+b)//L]+=1
            counts['points']+=1
    assert max(boxes.values(),default=0)<=2
    counts['double boxes']+=sum(v==2 for v in boxes.values())
    counts['moduli']+=1

def row(i,j):
    return 2*(2**i-1)*(2**j-1)-1
for i,j in combinations(primerange(2,50),2):
    p=row(i,j)
    if not isprime(p): continue
    D=int(n_order(2,p))
    if D%2:continue
    a=D//2
    m=a//(a&-a)
    assert (pow(2,j,m)-pow(2,j-i,m)-1)%m==0
    assert pow(2,a,p)==p-1
    counts['prime rows']+=1
    if isprime(a):
        counts['prime exponents']+=1
        print('prime case',i,j,p,a)

# Recount incidences by enumerating a, then by odd multiples of half-orders.
direct,grouped=Counter(),Counter()
for p in primerange(3,500):
    for e in range(1,4):
        X=p**e
        D=int(n_order(2,X))
        for a in range(1,151):
            if pow(2,a,X)==X-1:direct[a]+=X.bit_length()
        if D%2==0:
            for a in range(D//2,151,D):grouped[a]+=X.bit_length()
assert grouped==direct and counts['prime exponents'] and counts['double boxes']
print(dict(counts),'incidence totals',sum(direct.values()))
