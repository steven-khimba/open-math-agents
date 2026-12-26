"""Finite integer controls on virtual root factors and their overlaps."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from sympy import factorint, primerange

def val(n,r):
    j=0
    while n%r==0:
        n//=r
        j+=1
    return j

c=Counter()
records=defaultdict(list)
for p in primerange(3,201):
    for d in (1,2,4,8):
        f=p**d+1
        fac=factorint(f)
        assert f==prod(q**e for q,e in fac.items())
        for r in fac:
            if r==2: continue
            assert pow(p,d,r)==r-1 and (r-1)%(2*d)==0
            records[r].append((d,p))
        for u in (1,3,5,7,9,15,21):
            full=p**(d*u)+1
            assert full%f==0 and (full//f)%2==1
            lifted=1
            for r in fac:
                if r==2: continue
                extra=val(full,r)-fac[r]
                assert extra==val(u,r)
                lifted*=r**extra
            assert u%lifted==0
            c['virtual roots']+=1
            c['strict trims']+=int(u>1)
            c['positive lifting costs']+=int(lifted>1)

for r,entries in records.items():
    for (d,p),(e,q) in combinations(sorted(entries,reverse=True),2):
        assert p!=q and d%e==0
        L=isqrt(2*e)
        # Compare actual integer products and their residues in the proof.
        tab={}
        for i in range(L+1):
            for j in range(L+1):
                n=p**(d//e*i)*q**j
                b=n%r
                assert pow(b,2*e,r)==1
                if b in tab:
                    diff=abs(n-tab[b])
                    assert 0<diff and diff%r==0
                    assert r**e<=(p**d*q**e)**L
                    break
                tab[b]=n
            else: continue
            break
        else: raise AssertionError('missing overlap')
        c['overlap pairs']+=1
        c['unequal powers']+=int(d>e)
        for j in range(10):
            if all(r**(2**j)<=z<r**(2**(j+1)) for z in (p**d,q**e)):
                assert e<=32*4**j
                c['same bin']+=1
                break
for j in range(100):
    assert Fraction(j+1,2**j)==Fraction(2*j+4,2**j)-Fraction(2*j+6,2**(j+1))
print(dict(c))
