"""Direct subset tests for three reductions, using residue sets and no matrix arithmetic."""
from quartic_rows import matrices,rank,prime
from math import prod,gcd
from itertools import product,combinations
from functools import lru_cache
@lru_cache(None)
def powers(p,d):return {pow(x,d,p) for x in range(1,p)}
def subs(L):
    for i in range(1,len(L)+1):yield from combinations(L,i)
def compare(O,H):
    O,H=list(O),list(H)
    P=[p for p in O if p%8==5 and all(q%p in powers(p,2) for q in O if q!=p)]
    R=[q for q in O if q not in P]
    def first(T):
        a=prod(q**(2 if q in H else 1) for q in T)
        return a%8 in (1,7) and all((a if a%4==1 else -a)%p in powers(p,4) for p in P)
    def second(T):
        a=prod(T)
        return all((2*prod(O)//a if p in T else a)%p in powers(p,2) for p in O)
    def third(T):
        a=prod(T)
        return all((prod(O)//a if p in T else a)%p in powers(p,2) for p in O if p%4==1)
    direct=[not any(first(t) for t in subs(R+H)),
            not any(second(t) for t in subs([p for p in O if p%4==1])),
            not any(third(t) for t in subs([p for p in O if 2 in powers(p,2)]))]
    Q,tests=matrices(O,H)
    assert Q==P and direct==[rank(T)==n for T,n in tests]
    return all(direct)
L=[q for q in range(3,62,2) if prime(q)]
hits=total=0
for s in range(1,5):
    for O in combinations(L,s):
        for H in [()]+[(p,) for p in L if p not in O]:
            total+=1
            hits+=compare(O,H)
print('direct comparisons',total,'all ranks full',hits)
for O,H in [([5,29,109,349,3851,3931],[541]),([3,11,157],[]),([5,13,61],[]),([3,37,71,157,173],[])]:
    assert compare(O,H)
    # Test all signed placements of the exceptional odd primes and all odd valuation residues.
    # Odd terms are normalised by a negative sign at the first one.
    seen=live=0
    for occ in product(range(3),repeat=len(O+H)):
        for odd in product([1,3],repeat=len(O)):
            t=[1,1,1]
            for i,p,v in zip(occ,O+H,odd+(2,)*len(H)):t[i]*=p**v
            for e in (1,3):
                for s in (-1,1):
                    seen+=1
                    A=[t[0]*2**e,-t[1],s*t[2]]
                    if sum(A[1:])%16:continue
                    for p,i in zip(O+H,occ):
                        a,b=A[(i+1)%3],A[(i+2)%3]
                        if -a*pow(b,-1,p)%p not in powers(p,4):break
                    else:
                        live+=1
                        assert not any(occ)
    print(O,H,'placements with valuations/signs',seen,'all in even term',live)
