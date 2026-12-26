"""Finite controls for AllFive.md. Run from the directory of this file."""
from math import prod
from sympy import primerange, factorint
from check_whole import base
assert __debug__

def val(x):
    assert x>0
    return (0 if x%5 else 1+val(x//5))
def F(w,p,j,M):
    x=pow(2,w*p**(j-1),M)
    return (pow(x,p,M)+1)*pow(x+1,-1,M)%M

M=5**24
normal=exceptional=pair_count=0
for w in (4,8,16,32,64,128,256,512):
    for p in primerange(3,400):
        for j in range(1,9):
            c=F(w,p,j,M)
            assert c%5==1
            if p!=5:assert val((c-1)%M)==1+val(p-1)
            normal+=1
        if pow(2,w,p)==p-1:
            assert (p-1)%(2*w)==0
            exceptional+=1

# Test the local valuation identities also at primes not dividing B+1.
# This includes the negative sign even when no such prime divides a small B+1.
for p in primerange(7,500):
    if p%5 not in (1,4):continue
    for w in (4,16,64,256):
        c=[F(w,p,j,M) for j in range(1,22)]
        if p%5==1:
            assert all(val((z-p)%M)==val(p-1) for z in c)
            continue
        h=[val((z+p)%M) for z in c]
        if val(p+1)>1:assert max(h)==1
        best=h.index(max(h))
        for i,z in enumerate(c):
            for j in range(i):
                assert val((z-c[j])%M)==1+val(p**(i-j)-1)
                pair_count+=1
            if i!=best:assert h[i]<=2+val(abs(i-best))
        assert 4*(sum(h)-max(h))<=9*len(h)
print('Prime power quotients',normal,'first-index overlap primes',exceptional)
print('Exceptional pair identities',pair_count)

# Exact factorisations by trial division on the test range.
from check_whole import factors
def stripped(z):
    for q in (2,5):
        while z%q==0:z//=q
    return z
def test(w,m):
    Y=2**(w*m)+1
    fac=list(factors(Y))
    assert prod(z for _,z in fac)==Y
    H=prod(stripped(z+1) for q,z in fac if q>5)
    rhs=w
    count=0
    for p in primerange(3,m+1):
        d=p
        while m%d==0:
            rhs*=d
            count+=1
            d*=p
    assert H*2**(7*count+2)>=rhs

cases=[(w,m) for w in (1,2,4,8,16,32) for m in range(1,40//w+1,2)]
for w,m in cases:test(w,m)
print('Direct trial division cases',len(cases))

# A real overlap at w=4, m=17. The order-34 group pays for both 4 and 17.
w,m=4,17
y=2**(w*m)+1
a=factorint(y)
assert prod(p**e for p,e in a.items())==y and a[17]==2
assert all(base(int(p))==p for p in a)
assert any(q%5 in (2,3) and e%2 and q!=17 and (q-1)%(2*w*m)==0 for q,e in a.items())
print('Overlap example',a)
