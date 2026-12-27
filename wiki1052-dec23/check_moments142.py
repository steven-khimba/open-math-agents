"""Finite checks for the moment-isolation argument, not the asymptotic proof."""
from fractions import Fraction as F
from itertools import combinations
from math import prod, factorial
from sympy import primerange, Matrix

def moment(rows,k):
    return sum(F(1,h*2**t)**k for t,h in rows)

a=[(10,3),(10,15)]
b=[(9,5)]
assert moment(a,1)==moment(b,1) and moment(a,2)!=moment(b,2)
print("First-moment collision separated by second moment")
K=43
S=10**14
radius=10**6
hits={}
for k in primerange(2,K+1):
    for r in range(1,k):
        x=F(k*S,r)
        assert all(abs(x-y)>2*radius for y in hits)
        hits[x]=(k,r)
print("Disjoint satellite intervals",len(hits))
S=10000
rows=[[(S-1,3),(S+1,7),(2*S,1)],[(S,5),(S+3,1),(3*S,3)]]
K=7
B=20
clean=0
for k in primerange(2,K+1):
    if any(abs(r*t-k*S)<=K*B for group in rows for t,h in group for r in range(1,k)):
        continue
    clean+=1
    signed=[(r*t,F(sign,r*h**r)) for sign,group in zip((1,-1),rows) for t,h in group for r in range(1,K+1)]
    start=k*S-2*k*B
    Q=factorial(K)*prod(h for group in rows for _,h in group)**K
    prev=sum(c*2**(start-v) for v,c in signed if v<start)
    assert (Q*prev).denominator==1
    centre=sum(c/F(2**(v-start)) for v,c in signed if start<=v<=k*S+k*B)
    wanted=sum(sign*moment([(t,h) for t,h in group if abs(t-S)<=B],k) for sign,group in zip((1,-1),rows))/k
    assert centre==wanted*2**start
    assert (Q*2**(3*k*B)*centre).denominator==1 and abs(Q*centre)<1
    assert min(v for v,c in signed if v>k*S+k*B)>k*S+3*k*B
assert clean==2
print("Isolated rational clusters",clean)
values=[F(1,2**t*h) for t,h in [(2,1),(2,3),(3,1),(3,5),(4,1),(5,7)]]
checks=0
for count in range(1,6):
    for xs in combinations(values,count):
        for orders in combinations([2,3,5,7,11],count):
            mat=Matrix([[x**k for x in sorted(xs)] for k in orders])
            assert mat.det()>0
            checks+=1
print("Positive moment determinants",checks)
