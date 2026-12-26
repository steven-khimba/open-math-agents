"""Finite exact controls for the mod-five replacement and half quotient."""
from math import gcd
from sympy import primerange
def val(n):
    assert n>0
    v=0
    while n%5==0:
        n//=5
        v+=1
    return v
def half(d,s):
    return 2**d+1+s*2**((d+1)//2)
def sign(d):
    return 1 if d%8 in (1,7) else -1
assert __debug__
counts=[0,0]
for p in primerange(3,800):
    for j in (1,2,3):
        d=p**j
        if d>50000:continue
        g=d//p
        x=half(d,-sign(d))
        y=half(g,-sign(g))
        G,r=divmod(x,y)
        assert not r and G>1
        if p%4==3:assert G%5 in (2,3)
        else:assert G%5==1 and val(G-1)==1+val(g)+val(p-1)
        counts[0]+=1
print('Verified half quotients',counts[0])

for w in (1,2):
    B=2**w
    for d in range(3,180,2):
        for r in primerange(7,1500):
            if r%5 not in (2,3) or pow(B,d,r)!=r-1:continue
            if any(pow(B,j,r)==r-1 for j in range(1,d,2) if d%j==0):continue
            assert gcd(d,r)==1 and r>2*d
            # The quotient at d*r divided by the prime-index quotient at r.
            Q=(B**(d*r)+1)//(B**d+1)
            F=(B**r+1)//(B+1)
            T,rem=divmod(Q,F)
            assert rem==0 and T%5 in (1,4) and T%r==0 and T%(r*r)!=0
            assert (T//r)%5 in (2,3)
            counts[1]+=1
print('Verified nonresidue replacements',counts[1])

from sympy import divisors, mobius, factorint, n_order
from math import prod
checks=0
for w in (1,2):
    B=2**w
    for d in range(3,350,2):
        if len(factorint(d))<2:continue
        pos=neg=1
        for t in divisors(d):
            mu=mobius(d//t)
            if mu==1:pos*=B**t+1
            if mu==-1:neg*=B**t+1
        z,r=divmod(pos,neg)
        assert not r and z%5 in (1,4)
        checks+=1
print('Composite-support cyclotomic residue checks',checks)

for w in (1,2):
    for m in range(1,76,2):
        y=2**(w*m)+1
        if w==1:parts=[y]
        else:parts=[2**m+1+s*2**((m+1)//2) for s in (-1,1)]
        assert prod(parts)==y
        H=1
        for part in parts:
            for q,v in factorint(part).items():
                a=q**v+1
                while a%2==0:a//=2
                while a%5==0:a//=5
                H*=a
        f=factorint(m)
        assert H*2**(7*sum(f.values()))>=prod(p**(j*(j+1)//2) for p,j in f.items())
print('Direct small unitary sum comparisons',76)
