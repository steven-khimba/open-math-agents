"""Small checks of primitive groups, spacing and the exceptional-index sieve."""
from collections import Counter
from sympy import primerange, n_order, factorint
stats=Counter()

def v3(n):
    assert n
    u=0
    while n%3==0:
        n//=3
        u+=1
    return u

def H(x):
    y=x+1
    return y//(y&-y)//3**v3(y)

# Exact two-prime layers and their only possible contaminant.
for p in primerange(5,90):
    if p%3!=2:continue
    for r in primerange(3,145):
        if r==p: continue
        for i,j in [(1,1),(2,1),(1,2),(2,2)]:
            d=p**i*r**j
            if d>5000:continue
            u=d//(p*r)
            F=((2**d+1)*(2**u+1))//((2**(p*u)+1)*(2**(r*u)+1))
            prime=max(p,r)
            assert (F%prime==0)==(n_order(2,prime)==2*d//prime**(i if prime==p else j))
            assert F%(prime**2)!=0
            stats['mixed']+=1
            stats['removed']+=F%prime==0
            if r!=3: assert v3(F-1)==1+v3(r-1)
            if d<=160 and F%prime:
                Q=factorint(F)
                assert all(n_order(2,q)==2*d for q in Q)
                assert 6*max(H(q**e) for q,e in Q.items()) >= (d if r%3==2 else p**i)
                stats['factored']+=1

# Test the even case with a removed base across both relevant levels.
for w in range(1,9):
    B=2**(2**w)
    for p in factorint(B+1,limit=5000):
        if p>10000 or p%3!=2:continue
        M=3**10
        x=B%M
        F=[]
        for _ in range(2):
            F.append((pow(x,p,M)+1)*pow(x+1,-1,M)%M)
            x=pow(x,p,M)
        assert v3(F[0]-F[1])==1
        stats['even']+=1

def N(x,m):
    return (pow(-2,x*x,m)+pow(-2,x,m)-2)%m
M=3**25
for p in range(2,500,3):
    for q in range(2,p,3):
        assert v3(N(p,M)-N(q,M))==1+v3(p-q)
        stats['spacing']+=1

# List the complete candidate set below 3^100 (no probable-prime assumption).
# Keep composites that survive trial division, avoiding a need for prime proofs.
x=2
survivors=set()
for k in range(2,101):
    m=3**k
    good=[y for y in (x,x+m//3,x+2*m//3) if N(y,3*m)==0]
    assert len(good)==1
    x=good[0]
    if x>=5 and x%2 and all(x==p or x%p for p in primerange(3,10000)):
        survivors.add(x)
    stats['digits']+=1
print(dict(stats))
print('Candidates below 3^100 after trial division:', sorted(survivors))
# Include *every* integer 2 modulo 3, not just primes.
from fractions import Fraction
x=2
maxratio=Fraction(1)
for k in range(2,304):
    m=3**k
    good=[y for y in (x,x+m//3,x+2*m//3) if N(y,3*m)==0]
    assert len(good)==1
    x=good[0]
    if x>=3**300:break
    maxratio=max(maxratio,Fraction(m,x))
assert x>=3**300
print('Uniform ratio bound for p below 3^300:',maxratio.__ceil__())
