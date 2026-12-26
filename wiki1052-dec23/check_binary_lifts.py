"""Finite implications starting from 5 | m and v_3(n)=6."""
from math import gcd,prod
from pathlib import Path
from check_whole import base, factors
try:
    from gmpy2 import powmod
except ImportError:
    powmod=pow
assert __debug__

def initial(q,d):
    assert base(q)==q and q%3==2 and q>d
    assert pow(4,d,q)==q-1 and pow(4,d,q*q)!=q*q-1

initial(41,5)
assert 41**2+1==2*29**2
initial(10169,41)
initial(43249589,41)
for k,q,parent in ((2,37,73),(4,73,729),(8,17,67)):
    assert pow(10169,k,q)==q-1 and (parent+1)%q==0
pool=[43249589]
used={5,41,10169,*pool}
for line in Path(__file__).with_name('binary_lifts.txt').read_text().splitlines():
    t,i,j,h,*idx=map(int,line.split())
    assert t in (1,5) and 0<=i<=3 and 0<=j<=15 and 1<=h<120
    assert len(set(idx))==len(idx) and all(0<=l<len(pool) for l in idx)
    d=t*41**i*10169**j*prod(pool[l] for l in idx)
    p=4*d*h+1
    assert p>300 and p%3==2 and p not in used
    assert powmod(4,d,p)==p-1 and powmod(4,d,p*p)!=p*p-1
    # The complete prime support of p-1 is known by induction.
    qs={q for q,_ in factors(4*t*h)} | {pool[l] for l in idx}
    if i: qs.add(41)
    if j: qs.add(10169)
    rest=p-1
    for q in qs:
        assert rest%q==0
        while rest%q==0:rest//=q
        assert any(powmod(b,p-1,p)==1 and gcd(powmod(b,(p-1)//q,p)-1,p)==1
                   for b in range(2,150))
    assert rest==1
    pool.append(p)
    used.add(p)
assert len(pool)==2021 and prod(pool[2000:])>2**1100
assert 2**1999-4007>2**(2*990)
print('Distinct forced primes above 300 in list',len(pool))
print('Bit length of product of last 21',prod(pool[2000:]).bit_length())
print('Bit length of product of all list entries',prod(pool).bit_length())
print('Largest prime bit length',max(pool).bit_length())
