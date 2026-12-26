"""Finite tests for prime power columns and disjoint assignments."""
from collections import defaultdict, Counter
from itertools import combinations_with_replacement
from math import comb, log, prod, isqrt
from sympy import factorint, primerange
if not __debug__: raise RuntimeError("Assertions required")
counts=Counter()
for K in (2,3,4,5,6,8,10,12,16,24,32):
    columns=defaultdict(list)
    for p in primerange(3,260):
        z=p
        x=z**K
        if K>12:
            # Exercise the collision checks on small recipients only.
            f={}
            for r in primerange(3,500):
                b=x+1
                while b%r==0:
                    f[r]=f.get(r,0)+1
                    b//=r
        else:f=factorint(x+1)
        for r,v in f.items():
            if r==2:continue
            columns[int(r)].append((z,int(v)))
    for r,entries in columns.items():
        for j in range(1,max(v for z,v in entries)+1):
            m=r**j
            Z=[z for z,v in entries if v>=j]
            if len(Z)<2:continue
            counts['shared moduli']+=1
            if j>1:counts['higher prime powers']+=1
            for z in Z: assert pow(z,K,m)==m-1
            for l in (2,4):
                small=[z for z in Z if z**l<m]
                assert comb(len(small)+l-1,l)<=K
                vals=[prod(a) for a in combinations_with_replacement(small,l)]
                assert len(set(vals))==len(vals)
                assert all(w<m and pow(w,K,m)==1 for w in vals)
                counts['small products']+=len(vals)
            L=isqrt(2*K)
            for x,y in combinations_with_replacement(Z,2):
                if x==y:continue
                residues={pow(x,i,m)*pow(y,h,m)%m for i in range(L+1) for h in range(L+1)}
                assert len(residues)<=2*K<(L+1)**2 and m<=x**L*y**L
                counts['pair collisions']+=1
            W=[log(m)/(K*log(z)) for z in Z]
            assert sum(w for w in W if w>2/K)<=1+9*K**(-.25)+8*K**(-.5)
            counts['capacity']+=1
# Non-vacuous product examples: choose primes in small root sets.
for r in primerange(13,30000):
    K=(r-1)//2
    roots=[p for p in primerange(3,isqrt(r)+1) if pow(p,K,r)==r-1]
    if len(roots)<3:continue
    for l in (2,4):
        small=[p for p in roots if p**l<r]
        if len(small)<2:continue
        vals=[prod(t) for t in combinations_with_replacement(small,l)]
        assert len(vals)==len(set(vals))<=K
        assert all(w<r and pow(w,K,r)==1 for w in vals)
        counts[f'degree {l} tests']+=1
print(dict(counts))
