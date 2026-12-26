"""Exact square and exceptional-row checks on the PrimeLedger samples."""
from math import isqrt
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
                W=2*d*xx+d-k*D
                delta=(d+(1-2*s)*k*D)**2-4*d*k*K*dp
                assert W**2==4*d*k*D*(x+s)+delta
                if delta==0:
                    assert d==k==1
                    totals['zero discriminants']+=1
                    if (s==0 and J>1) or (s==1 and not v):
                        assert gcd(x+s,D)==1
                        assert isqrt(D)**2==D and isqrt(x+s)**2==x+s
                        assert 4*K*dp==(1+(1-2*s)*D)**2
                        if s:
                            assert x<=8
                            totals['small G']+=1
                        else:
                            assert (D+1)%q==0 and W==2*(xx-D)+D+1
                            totals['E identities']+=1
                    if i>=2:
                        z,c,h=older
                        assert (2*c*z+c-h)**2==2*c*h*W+c*c+h*h-2*c*h*D
                        assert h*W==2*c*z*z+2*(c-h)*z+h*(D-1)
                        assert c*c+h*h!=2*c*h*D
                        totals['predecessors']+=1
        older=prev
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

# Prescribe a rational tail for a local E configuration. It need not
# come from any integer with the required remaining prime powers.
for z in [2,3,7,8,11,13,16,17]:
    I2=140600*15626//25
    tail=Fraction(I2+1,I2)
    middle=tail*Fraction(15626,15625)
    start=middle*Fraction(380,379)
    previous=start*Fraction(z+1,z)
    assert middle==Fraction(140609,140600) and start==Fraction(371,370)
    assert gcd(370,379)*gcd(371,380)==1 and primes(380)-primes(370)=={19}
    assert gcd(140600,15625)==25 and gcd(140609,15626)==1
    D0=previous.numerator-previous.denominator
    K0=gcd(previous.denominator,z)*gcd(previous.numerator,z+1)
    W=2*379+1-9
    assert W**2==4*9*15625 and 4*25==(1+9)**2
    assert (2*D0*z+D0-K0)**2==2*D0*K0*W+D0**2+K0**2-2*D0*K0*9
    assert K0*W==2*D0*z*z+2*(D0-K0)*z+K0*(9-1)
    assert D0**2+K0**2!=2*D0*K0*9
print("8 synthetic E predecessor checks passed")
