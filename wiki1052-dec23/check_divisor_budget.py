"""Small exact controls for the layer accounting and parity counts."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import Counter
from sympy import factorint, divisors, totient, mobius, n_order
if not __debug__:raise RuntimeError('Assertions required')
stats=Counter()
for b in range(1,21):
    for c in range(1,211,2):
        if b*c>420:continue
        primes=factorint(c)
        idx=divisors(c)
        inputs={}
        for d in idx:
            v=prod(F(2**(b*t)+1)**int(mobius(d//t)) for t in divisors(d))
            N=b*int(totient(d))
            g=b*d//prod(factorint(d))
            assert v.denominator==1
            L=2**N/v
            if g>=8:
                err=2*F(1,2**g)**2
                lead=1-F(int(mobius(prod(factorint(d)))),2**g)
                assert abs(L-lead)<=err
            inputs[d]=int(v)
            stats['layers']+=1
        Y=2**(b*c)+1
        assert prod(inputs.values())==Y
        # Treat every index prime as nonsplit, the maximal correction list.
        before=inputs.copy()
        for r,h in primes.items():
            if Y%r:continue
            i=int(n_order(2**b,r))//2
            assert c%i==0 and i%r
            for j in range(1,h+1):
                d=i*r**j
                assert before[d]%r==0 and before[d]%(r*r)
                inputs[d]//=r
                inputs[i]*=r
                if len(factorint(d))==1:
                    assert (2**b+1)%r==0
                stats['moves']+=1
        assert prod(inputs.values())==Y
        changed=[d for d in idx if before[d]!=inputs[d]]
        assert len(changed)<=len(primes)+sum(primes.values())
        assert sum(abs(mobius(d)) for d in changed)<=2*len(primes)
        stats['decompositions']+=1
for w in range(2,7):
    for es in product(range(1,7),repeat=w):
        T=prod(e+1 for e in es)
        pos,neg=1,0
        for e in es:
            pos,neg=pos+e*neg,neg+e*pos
        assert pos+neg==T and pos-neg==prod(1-e for e in es)
        assert T*T<=max(pos**3,4*pos**2)
        stats['parity']+=1
for h,l,v in product(range(1,5),(3,5,7,11,13,17,19,23,29,31),range(4)):
    g=2**h*l**v
    assert any(z%3==2 or z%5 in (1,4) for z in (g,g*l))
    stats['successive residues']+=1
print(dict(stats))
