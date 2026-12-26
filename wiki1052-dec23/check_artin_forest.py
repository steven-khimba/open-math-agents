"""Finite controls for ArtinForest.md. Standard library only, assertions required."""
from itertools import product
from math import gcd, prod
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")

def primes(n):
    flags = bytearray([1])*(n+1)
    for i in range(2,n+1):
        if flags[i]:
            yield i
            for j in range(i*i, n+1, i):
                flags[j]=0

# Product tail >= 1 - sum_{n>N} 1/(n(n-1)) = 1 - 1/N.
# ln 2 = sum_{j>=1} 2^-j/j, omitted tail < 2^-50.
N=100000
A = prod(1-F(1,p*(p-1)) for p in primes(N))
l = sum(F(1,j*2**j) for j in range(1,51))
low, high = A*(1-F(1,N))/(l+F(1,2**50)), A/l
for k,threshold in [(2,21244),(3,15242)]:
    lo, hi=low/(k+low),high/(k+high)
    print("exponent denominator shift",k,"endpoints displayed as floats",float(lo),float(hi))
    assert lo > F(threshold,100000)

count=0
for p in primes(500):
    if p==2: continue
    orbit = {pow(2,j,p) for j in range(1,p)}
    if len(orbit)!=p-1: continue
    for L in (0,1,7,128):
        roots={(1-pow(2,-j,p))%p for j in range(L+1,L+p)}
        assert roots==set(range(p))-{1}
        count+=len(roots)
print("forced residue cases", count)

# All increasing labelled forests through 8 vertices and every
# choice of split or good at each unary node.
count=0
for n in range(1,9):
    for parents in product(*(range(-1,j) for j in range(n))):
        deg=[parents.count(j) for j in range(n)]
        unary=[j for j in range(n) if deg[j]==1]
        leaves={j for j in range(n) if deg[j]==0}
        for mask in range(1<<len(unary)):
            split={j for i,j in enumerate(unary) if mask>>i&1}
            K=len(leaves)+len(unary)-len(split)
            P=sum(parents[j] in split for j in split|leaves)
            assert n<=3*K+P
            if not split: assert n<=2*K
            count+=1
print("marked forests",count)

count=noncoprime=0
for word in product((2,4,6,10,14),repeat=5):
    A,B=1,0
    for c in word:
        A,B=c*A,c*B+1
    assert 0<B<A and ((A-B==1)==all(c==2 for c in word))
    for h in (1,5,17):
        for y in range(3,30,2):
            x=1+(y-1)*2**h
            z=x
            for c in word:
                z=c*z-1
            assert z==A*x-B==A*2**h*(y-1)+(A-B)
            for small,other,total in [(B,z,A*x),(A-B,A*2**h*(y-1),z)]:
                g=gcd(small,other)
                assert total%g==0 and gcd(small//g,other//g)==1
                assert (small//g)**4*g**3<=small**4
                noncoprime+=g>1
                count+=1
print("affine triples",count,"with gcd > 1",noncoprime)
