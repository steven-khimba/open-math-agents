"""Finite controls for both sides of the weighted filter, with varied cutoffs."""
from math import log, sqrt, prod, isclose
from collections import defaultdict

limit = 40000
spf = list(range(limit+1))
for p in range(2,201):
    if spf[p] == p:
        for i in range(p*p,limit+1,p):
            spf[i] = min(spf[i],p)

def factors(m):
    while m>1:
        p = spf[m]
        k = 0
        while m%p == 0:
            k += 1
            m //= p
        yield p,k

for L in (4,8,16,32):
    z = L/log(L)
    def w(p,k):
        return k**4*(1 if p<=sqrt(z) else z**(2/3)*(log(z)/log(p))**2)
    weight = [prod(w(p,k) for p,k in factors(i)) for i in range(limit+1)]
    harmonic = sum(weight[m]/m for m in range(1,limit+1))
    inverse = [0.]*(limit+1)
    for m in range(1,limit+1):
        for n in range(m,limit+1,m):
            inverse[n] += 1/sqrt(weight[m])
    for n in range(1,limit+1):
        product = prod(1+sum(1/sqrt(w(p,j)) for j in range(1,k+1))
                       for p,k in factors(n))
        assert isclose(product,inverse[n],rel_tol=1e-12)
    for cutoff in (1,50,1000):
        counts = defaultdict(int)
        lost = kept = 0
        for d in range(55,501):
            bad = 0
            for m in range(1,limit//d+1):
                if weight[m]*d > cutoff*m:
                    bad += 1
                else:
                    counts[m*d] += d
                    kept += 1
            assert bad <= harmonic*d/cutoff
            lost += bad
        for n,total in counts.items():
            assert total <= sqrt(n*cutoff)*inverse[n]*(1+1e-12)
        assert lost and kept
        print('L',L,'cutoff',cutoff,'discarded',lost,'retained',kept)
print('Passed 160000 divisor products and 12 source/target filter runs.')
