"""Finite exact checks for LocalModels. No use of primality heuristics."""
from fractions import Fraction as F
from math import isqrt, prod
from bisect import bisect_right

limit = 2_000_000
sieve = bytearray(b'\x01')*(limit+1)
sieve[:2] = b'\x00\x00'
for p in range(2,isqrt(limit)+1):
    if sieve[p]:
        sieve[p*p::p] = bytes((limit-p*p)//p+1)
primes = [p for p in range(39,limit+1)
          if sieve[p] and p%20 in (11,19) and p%13 not in (5,8)]
assert primes[:3] == [59,71,79]
gap = F(65*67,64*68)
selected = []
checks = 0
for i,p in enumerate(primes):
    if 131<=p<=1_000_000:
        assert primes[i+5] <= 2*p, p
        checks+=1
    if gap>F(p*p+1,p*p):
        gap*=F(p*p,p*p+1)
        selected.append(p)
assert selected[:4]==[59,71,79,179]
assert 1<gap<1+F(1,10**14)
print('five-successor intervals',checks)
print('greedy prefix',selected)
print('remaining relative gap',float(gap-1))

def valuation(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k

# A concrete finite example with a=16 and all primes <=100 checked.
# Prove primality of the moving supplier by the Proth criterion.
a=16
core={3:1,5:1,7:1,13:1,67:1,59:2}
aux={r:16 for r in [17,1741,65537,101,103,107]}
assert all(sieve[r] for r in [*core,*aux])
f={2:a,**core,**aux}
num=prod(r**e+1 for r,e in f.items())
den=2*prod(r**e for r,e in f.items())
assert valuation(num,2)+1==valuation(den,2)
assert (2**a+1)==65537 and 59**2+1==2*1741
support=sorted(set(core)|set(aux)|{r for r in range(3,101) if sieve[r]})
res,mod=0,1
for r in support:
    gap=valuation(den,r)-valuation(num,r)
    assert gap>=0 and (not gap or r!=3)
    v=1 if gap==0 else r**gap-1
    m=r**(gap+1)
    res += mod*((v-res)*pow(mod,-1,m)%m)
    mod*=m
k=mod.bit_length()+24
base=1<<k
coef=(res-1)*pow(base,-1,mod)%mod
if coef%2==0:
    coef+=mod
for j in range(100000):
    p=1+base*(coef+2*j*mod)
    if any(p%r==0 for r in range(3,500,2)):
        continue
    if pow(2,p-1,p)!=1:
        continue
    witness=next((x for x in range(3,100) if pow(x,(p-1)//2,p)==p-1),None)
    if witness:
        break
else:
    raise RuntimeError('No Proth witness')
assert p-1<base**2 and p>num
print('Proth certificate',k,j,witness,'prime bits',p.bit_length())
num*=p**3+1
den*=p**3
for r in [2,*support]:
    assert valuation(num,r)==valuation(den,r)
ratio=F(num,den)
assert ratio.denominator==p**3
assert F(999,1000)<ratio<1
print('exactly balanced primes through 100 and every other base except the cubic supplier')
print('n bits', (den//2).bit_length(),'ratio',float(ratio))
