"""Small exact checks of the series, opposite signs and the no-carry step."""
from itertools import combinations_with_replacement
from math import prod

def v2(x):
    return (x & -x).bit_length()-1

choices=[(b,t) for b in (1,3,5) for t in range(1,6) if b*2**t>=4]
cases=negative=gaps=rows=0
for size in range(1,5):
    for factors in combinations_with_replacement(choices,size):
        B=24
        U=prod(1-b*2**t for b,t in factors)
        coeff=[1]+[0]*(B-1)
        for b,t in factors:
            for j in range(t,B):
                coeff[j]+=b*coeff[j-t]
        Y=0
        for k in range(1,B+1):
            Y+=coeff[k-1]<<(k-1)
            assert (U*Y-1) % (1<<k)==0
            for R in (-5,1,3):
                X=(R*pow(U,-1,1<<k))%(1<<k)
                if 2*X>1<<k:
                    X-=1<<k
                assert (X-R*Y)%(1<<k)==0
                negative+=X<0
                if 2*abs(R)*Y<1<<k:
                    assert X==R*Y
                    gaps+=1
                cases+=1
        H=abs(U)
        if all(t>=2 for b,t in factors):
            t0=min(t for b,t in factors)
            if sum(t==t0 for b,t in factors)==1:
                assert v2(H-1)==(t0 if size%2==0 else 1)
                rows+=1
for j in range(16,2049):
    assert 4*(8*j+4)<1<<j
print(dict(signed_truncations=cases,negative=negative,no_wrap=gaps,unique_minimum=rows))

from itertools import combinations
from sympy import primerange
primes=list(primerange(3,62))
tested=ties=0
for size in (2,4,6):
    for group in combinations(primes,size):
        t=min(v2(q+1) for q in group)
        w=v2(prod(group)-1)
        if not 2<=t<w:
            continue
        l=min(t,w-t)
        terms=[(q+1)>>t for q in group if v2(q+1)<t+l]
        assert sum(terms)%(1<<l)==0
        assert (sum(terms)-1).bit_count()>=l
        assert sum(z.bit_count() for z in terms)>=l+1
        assert sum(z.bit_count()==1 for z in terms)<=(l+1)//2+1
        h=prod(z>>v2(z) for z in terms)
        assert 1<<l <= 4*h**4
        tested+=1
        ties+=sum(z%2 for z in terms)>1
print(dict(carry_tests=tested,coincident_minima=ties))
assert tested and ties

ms=[(1<<t)-1 for t in (2,3,5,7,13,17,19,31,61)]
pure=0
for size in range(2,len(ms)+1,2):
    for group in combinations(ms,size):
        x=2*prod(group)-1
        assert v2(x-1)==1+min(v2(q+1) for q in group)
        for e in (1,3,5,7):
            assert v2(x**e-1)==v2(x-1)
        pure+=1
print(dict(pure_rows=pure))
