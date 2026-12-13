"""Independent enumeration via a fourth power and a squarefree prime support with exponents 5,6,7."""
import sys
from math import isqrt, gcd
N = 10 ** int(sys.argv[1])
M = isqrt(isqrt(N))
sieve = bytearray([1])*(M+1)
for p in range(2,isqrt(M)+1):
    if sieve[p]:
        sieve[p*p::p] = bytes((M-p*p)//p+1)
primes = [p for p in range(2,M+1) if sieve[p] and p**5<=N]
def kernels(k=1,start=0):
    yield k
    for i in range(start,len(primes)):
        p=primes[i]
        if k*p**5>N: break
        for e in (5,6,7):
            if k*p**e<=N: yield from kernels(k*p**e,i+1)
total=even=0
buckets=[0]*16
small=set()
for k in kernels():
    n=isqrt(isqrt(N//k))
    total+=n
    even+=n if k%2==0 else n//2
    for i in range(1,17,2):
        if k%2: buckets[k%16]+=(n+16-i)//16
    if N<=10**12:small.update(k*i**4 for i in range(1,n+1))
pairs=sum(x*(x-1)//2 for x in buckets)+sum(buckets[i]*buckets[16-i] for i in (1,3,5,7))
print('total',total,'even',even,'pairs',pairs)
if small:
    hits=primitive=0
    odds=sorted(x for x in small if x%2)
    for i,x in enumerate(odds):
        for y in odds[:i]:
            for z in [x-y,x+y]:
                if z in small:
                    hits+=1
                    primitive+=gcd(x,y)==1
    print('exact',hits,'primitive',primitive)
