"""Finite exact checks for the reduced suffix ledger, independent of abc."""
from collections import Counter
from fractions import Fraction
from math import gcd,prod
from random import Random
from sympy import factorint, primerange
from functools import lru_cache

r = Random(1052)
totals = Counter()

@lru_cache(maxsize=50000)
def primes(x):
    return frozenset(factorint(x))

def check(rows):
    m=len(rows)
    power=[x for x,q in rows]
    ratio=Fraction(prod(x+1 for x,q in rows),prod(power))
    S=set(q for x,q in rows)
    first=len(primes(ratio.denominator))
    new=0
    prev=[]
    for i,(x,q) in enumerate(rows):
        I,L=ratio.denominator,ratio.numerator
        D=L-I
        T=x+1
        J,A=gcd(I,x),gcd(L,T)
        K=J*A
        U=T//A
        ratio*=Fraction(x,T)
        ip,lp=ratio.denominator,ratio.numerator
        dp=lp-ip
        assert I*T==K*ip and L*x==K*lp and D*x==I+K*dp
        assert D*T<=(m+2)**2*I
        S.remove(q)
        su=primes(U)
        si=primes(I)
        assert su<=S and primes(ip)<=S
        v=len(su-si)
        assert len(primes(ip))-len(si)==v-int(J>1)
        new+=v+int(J==1)
        label=('A' if v else 'Z') if J>1 else ('B' if v else 'F')
        totals[label]+=1
        if label in 'FZ':
            assert primes(ip)<=si and (D+K*dp)%prod(su)==0
        if label=='Z':
            assert (K*gcd(I,U))%prod(primes(x*T))==0
        if prev:
            xx,d,k=prev
            for s in (0,1):
                E=(d-k*D)*xx+k*(K*dp-(1-s)*D)
                assert k*D*(x+s)==d*xx*xx+E
                if E==0:
                    assert (k*D*A)%(xx*xx)==0
                    totals['zero errors']+=1
                totals['identities']+=1
        prev=x,D,K
    assert ratio==1 and new==m-first
    totals['lists']+=1

for n in [6,60,90,87360,146361946186458562560000]:
    rows=sorted((q**e,q) for q,e in factorint(n).items())
    for mask in range(1,2**len(rows)):
        check([row for i,row in enumerate(rows) if mask>>i & 1])
for n in range(2,12002):
    check(sorted((q**e,q) for q,e in factorint(n).items()))
ps=list(primerange(2,90))
for trial in range(2500):
    check(sorted((q**r.randrange(1,7),q) for q in r.sample(ps, r.randrange(5,20))))
print(dict(totals))
