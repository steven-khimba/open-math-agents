"""Finite check of the local completion in EscapingModels, using a Proth prime."""
from fractions import Fraction as F
from math import prod, isqrt

def valuation(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k

def prime(r):
    return r>=2 and all(r%i for i in range(2,isqrt(r)+1))

T,J,a=3,100,16
core=[5,7,11,17,23]
aux=[3,65537,29,31,37,41]
assert all(prime(r) for r in core+aux)
assert 2**a+1 in aux
assert all(T<p<=T**32 and all((p+1)%q for q in core) for p in core)
assert prod(F(p+1,p) for p in core)>F(3,2) # 2 exp(-1/3)<3/2
f={2:a,**{r:1 for r in core},**{r:16 for r in aux}}
num=prod(r**e+1 for r,e in f.items())
den=2*prod(r**e for r,e in f.items())
assert valuation(num,2)+1==valuation(den,2)
support=sorted(set(core+aux)|{r for r in range(3,J+1) if prime(r)})
res,mod=0,1
for r in support:
    gap=valuation(den,r)-valuation(num,r)
    assert gap>=0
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
num*=p+1
den*=p
for r in [2,*support]:
    assert valuation(num,r)==valuation(den,r)
ratio=F(num,den)
assert ratio.denominator==p and F(T-1,T)<ratio<1
print('T, cutoff, binary exponent', T,J,a)
print('Proth power, search index, witness',k,j,witness)
print('bits in n, unpaid prime', (den//2).bit_length(),p.bit_length())
print('reduced ratio',float(ratio))
print('exact valuations through cutoff and at all present primes except P')
