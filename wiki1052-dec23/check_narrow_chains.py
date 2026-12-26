"""Finite checks for the variable-multiplier sieve in NarrowChains.md."""
from itertools import product, combinations
from math import comb, prod
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")

def check():
    count = 0
    for length in range(1,5):
        for multipliers in product((2,4,6,8),repeat=length):
            forms = [(1,0)]
            for u in multipliers:
                a,c = forms[-1]
                forms.append((a*u,c*u+1))
            assert all(0<=c<a for a,c in forms)
            det = [a*v-b*c for (a,c),(b,v) in combinations(forms,2)]
            assert min(det)>0
            bad = prod(det)*prod(a for a,c in forms)
            primes = [p for p in (11,13,17,19,23,29,31,37) if bad%p][:5]
            d = len(forms)
            assert all(len({c*pow(a,-1,p)%p for a,c in forms})==d for p in primes)
            X = 151
            hits = [sum(any((a*x-c)%p==0 for a,c in forms) for p in primes)
                    for x in range(1,X+1)]
            for level in (2,4):
                estimate = sum((-d)**j*sum(Fraction(X,prod(z)) for z in combinations(primes,j))
                               for j in range(level+1))
                error = sum(d**j*len(list(combinations(primes,j))) for j in range(level+1))
                assert hits.count(0)<=estimate+error
                upper = sum(sum((-1)**j*comb(h,j) for j in range(level+1)) for h in hits)
                assert hits.count(0)<=upper and abs(upper-estimate)<=error
            count += 1
    print(count, "multiplier lists, 2 Bonferroni levels each")

if __name__=="__main__":
    check()
