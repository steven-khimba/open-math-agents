"""Look for a counterexample to backwards greedy outside exact solutions."""
from itertools import combinations
from math import prod
from fractions import Fraction
from sympy import primerange
def optimum(rows):
    costs={(): (1,1,1)}
    for k in range(1,len(rows)+1):
        for S in combinations(rows,k):
            r=Fraction(prod(x+1 for x in S),2*prod(S))
            d=r.denominator-r.numerator
            prev=[costs[S[:i]+S[i+1:]] for i in range(k)]
            costs[S]=(d,max(d,min(v[1] for v in prev)),max(d,min((v[0],x,v[2]) for x,v in zip(S,prev))[2]))
    return costs[rows]
for k in (3,4,5):
    count=bad=0;worst=1;w=None
    for rows in combinations(list(map(int,primerange(3,62))),k):
        if prod(x+1 for x in rows)>=2*prod(rows):continue
        count+=1
        d,m,g=optimum(rows)
        if g>m:
            bad+=1
            if Fraction(g,m)>worst:worst=Fraction(g,m);w=(rows,d,m,g)
    print(k,count,bad,w)
from random import Random
r=Random(1052)
primes=list(map(int,primerange(3,100)))
hits=miss=0
for _ in range(12000):
    rows=tuple(sorted(p**r.choice([1,1,1,1,2,3]) for p in r.sample(primes,7)))
    if prod(x+1 for x in rows)>=2*prod(rows):continue
    hits+=1
    d,m,g=optimum(rows)
    if g>m:
        miss+=1
        if miss<=3: print('greedy counterexample',rows,d,m,g)
print('random mixed powers',hits,miss)
# Bias towards dense successor relations, where the full defect may be small.
from sympy import isprime
hits=miss=0
for _ in range(5000):
    rows=[r.choice([3,5,7,9,11,13,17,25,27,49])]
    for step in range(50):
        if len(rows)>=7:break
        x=2**r.randint(1,4)*prod(r.sample(rows,r.randint(1,min(2,len(rows)))))-1
        if x>=2**50 or x in rows or not isprime(x) or rows[0]%x==0:continue
        rows.append(x)
    rows=tuple(sorted(rows))
    if prod(x+1 for x in rows)>=2*prod(rows):continue
    hits+=1
    d,m,g=optimum(rows)
    if g>m:
        miss+=1
        if miss<=3: print('successor counterexample',rows,d,m,g)
print('successor biased',hits,miss)
