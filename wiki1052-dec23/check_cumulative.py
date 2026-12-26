from fractions import Fraction as F
from math import prod, factorial, isqrt
if not __debug__: raise RuntimeError("Assertions required")
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def lower_exp(x):return sum(x**j/factorial(j) for j in range(40))
# gamma >= H_m - log(m+1)
assert lower_exp(F(691,100))>1001
assert sum(F(1,j) for j in range(1,1001))-F(691,100)>F(575,1000)
C2upper=prod(1-F(1,(p-1)**2) for p in range(3,500) if prime(p))
assert 2*C2upper/lower_exp(F(575,1000))<F(3,4)
print('Upper bound for sieve constant',float(2*C2upper/lower_exp(F(575,1000))))
# Greedily build simple primes with no target paid twice, in both orders.
def odd_children(x):
    v=x+1
    while v%2==0:v//=2
    r=3
    while r*r<=v:
        if v%r==0:
            yield r
            while v%r==0:v//=r
        r+=2
    if v>1:yield v
primes=[q for q in range(3,6000,2) if prime(q)]
count=0
for listing in (primes,primes[::-1],primes[::3]+primes[1::3]):
    seen=set(); selected=set()
    for p in listing:
        Q=set(odd_children(p))
        if not Q.intersection(seen):
            selected.add(p);seen.update(Q)
    for lower in [7,11,53,113,313]:
        for floor in [3,5,7]:
            A=F(1);increments=[]
            for j in range(13):
                X=lower*2**j
                earlier=[q for q in selected if lower<=q<X]
                assert A==prod(1+F(1,q) for q in earlier)
                forbidden=[q for q in primes if q<floor]+earlier
                block=[p for p in selected if X<=p<2*X]
                assert sum(any((p+1)%q==0 for q in forbidden) for p in block)<=len(forbidden)
                assert A*prod(1-F(1,q-1) for q in earlier)<=1
                nxt=A*prod(1+F(1,p) for p in block)
                increments.append(A*(nxt/A-1))
                A=nxt
                count+=1
            assert sum(increments)==A-1
print(count,'finite recurrence and exclusion checks')
