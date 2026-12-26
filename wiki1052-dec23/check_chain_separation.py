"""Finite local controls for ChainSeparation.md. No huge towers evaluated."""
from fractions import Fraction
from math import gcd,prod
from itertools import product


from bisect import bisect_right
from math import isqrt
prime_list=[p for p in range(2,10001) if all(p%i for i in range(2,isqrt(p)+1))]
def primes(n):
    assert n<=10000
    return prime_list[:bisect_right(prime_list,n)]

def val(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def part(n,S):
    return prod(p**val(n,p) for p in S)

counts=[0]*5
def test(xs,steps,P,Q):
    M=1
    A=Fraction(P,Q)
    states=[]
    marked=0
    for i,x in enumerate(xs):
        A*=Fraction(x+1,x)
        E=Q*x-P*(xs[0]+1)*M
        assert A==1-Fraction(E,Q*x)
        if E<=0:
            return
        counts[0]+=1
        if E>Q:
            if i==0:
                assert x<=(2*Q+1)*(E-Q)
            else:
                assert (2*Q+1)*(E-Q)>=steps[i-1]
            assert 1-A*prod(Fraction(y+1,y) for y in xs[i+1:])>=Fraction(E-Q,Q*x)
            counts[1]+=1
            break
        if i:
            m=steps[i-1]
            assert E==m*prev-Q and m<=2*Q
            S=[p for p in primes(2*Q) if val(M//m,p)>val(Q,p)]
            if part(m,S)!=m or any(xs[i-1]%p==0 or x%p==0 for p in primes(2*Q)):
                marked+=1
                states=[]
                counts[2]+=1
            else:
                assert part(E+Q,S)==m*part(Q,S)
                assert prev==(E+Q)//m
                counts[3]+=1
                if not states:
                    start=i-1
                    states=[prev]
                if E in states:
                    d=len(states)-states.index(E)
                    assert all(steps[j]==steps[j+d] for j in range(start,i-d))
                    assert i-start<d*xs[start]
                    counts[4]+=1
                states.append(E)
                assert len(states)-1<Q*(xs[start]+2)
        prev=E
        if i<len(steps):
            M*=steps[i]
    assert marked<=3*len(primes(2*Q))+sum(val(Q,p) for p in primes(Q))

for start in range(2,27):
    for steps in product(range(2,7),repeat=4):
        xs=[start]
        for m in steps:
            y=m*xs[-1]-1
            if gcd(y,prod(xs))!=1:
                break
            xs.append(y)
        else:
            for Q in range(2,18):
                P=(Q*start-1)//(start+1)
                if P>0:
                    test(xs,steps,P,Q)
# Exercise genuine long repeats via Cunningham chains with m=2.
for x in range(3,5000,2):
    xs=[x]
    while len(xs)<10 and gcd(prod(xs),2*xs[-1]-1)==1:
        xs.append(2*xs[-1]-1)
    if x<750: test(xs,[2]*(len(xs)-1),(x-1)//2,(x+1)//2)
    test(xs,[2]*(len(xs)-1),x-1,x+1)
print('prefixes, exits, marks, reverse steps, repeated states',counts)
assert min(counts)>0
