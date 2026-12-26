"""Finite exact checks of ordered sampling, sign choice and transfer."""
from itertools import permutations, product, combinations
from math import prod,perm,isqrt
from fractions import Fraction as F
from collections import Counter
if not __debug__:raise RuntimeError('Assertions required')
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
Q=[q for q in range(5,32) if prime(q)]
H=sum(F(1,q) for q in Q)
cases=0
for X in [500,3000,12000]:
    primes=[p for p in range(X,2*X) if prime(p)]
    for pool in [primes,primes[::5],[p for p in primes if (p+1)%5==0],
                 [p for p in primes if (p+1)%7 and (p+1)%11]]:
        N=len(pool)
        profiles=Counter(tuple(q for q in Q if (p+1)%q==0) for p in pool)
        for k in range(1,4):
            test={}
            loss=F()
            for t in permutations(Q,k):
                d=prod(t)
                count=sum((p+1)%d==0 for p in pool)
                diff=F(count,N)-F(1,d)
                loss+=abs(diff)
                test[t]=1 if diff>=0 else -1
            lhs=F()
            for support,freq in profiles.items():
                r=len(support)
                if r<k:continue
                u=F(sum(test[t] for t in permutations(support,k)),perm(r,k))
                lhs+=F(freq,N)*perm(r,k)*u
                if r>=2*k:
                    b=r//k
                    blocks=sum(sum(test[t[j*k:(j+1)*k]] for j in range(b)) for t in permutations(support))
                    assert F(blocks,b*perm(r,r))==u
            iid=sum(F(test.get(t,0),prod(t)) for t in product(Q,repeat=k))
            assert lhs-iid==loss
            assert loss>=0
            cases+=1
print(cases,'exact signed identities and block checks passed')
