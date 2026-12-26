"""Finite local controls, independent of the asymptotic sieve bounds."""
from itertools import combinations
from math import prod, gcd
from sympy import primerange, n_order, factorint, totient
paths = subsets = pairs = 0
for q in primerange(3, 300):
    for k in (1, 2, 4):
        leaves = []
        for r in primerange(3, 100):
            if pow(q,k,r)!=r-1: continue
            assert n_order(q,r)==2*k
            for s in primerange(r+1, 500):
                if pow(q,k*r,s)!=s-1 or pow(q,k,s)==s-1: continue
                assert n_order(q,s)==2*k*r and (s-1)%(2*k*r)==0
                assert s not in leaves
                leaves.append(s)
                e = k*r*s
                assert pow(q,e,s*s)==s*s-1 and pow(q,e,r*r)==r*r-1
                paths+=1
        for a,b in combinations(leaves,2):
            e=k*a*b*prod(range(1,101,2))
            assert all(pow(q,e,s*s)==s*s-1 for s in (a,b))
            pairs+=1
for q in primerange(3, 50):
    for k in (1,2):
        for d in (3,5,7,15,21,35):
            D=k*d
            if (q**D).bit_length()>105: continue
            small=1
            for z,f in factorint(q**D+1).items():
                if z==2: continue
                if n_order(q,z)==2*D:
                    assert gcd(z,d)==1 and (z-1)%(2*D)==0
                else:
                    small*=z**f
            assert (d*prod(q**(D//s)+1 for s in factorint(d)))%small==0
            subsets+=1
crts=0
for k in (1,2,4):
    for r in primerange(3,35):
        if (r-1)%(2*k): continue
        for s in primerange(r+1,160):
            if (s-1)%(2*k*r): continue
            roots=[u for u in range(1,s) if n_order(u,s)==2*k*r]
            assert len(roots)==k*totient(r)
            for u in roots:
                assert sum(pow(u+i*s,k*r,s*s)==s*s-1 for i in range(s))==1
            residues={u for u in range(1,r*s) if pow(u,k,r)==r-1 and u%s in roots}
            assert len(residues)==k*len(roots)
            crts+=1
print(paths,'paths,',pairs,'sibling pairs,',subsets,'factorisations,',crts,'CRT counts')
