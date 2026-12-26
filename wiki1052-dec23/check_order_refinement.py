"""Finite tests for the two order cutoffs in the UnitarySums draft."""
from sympy import primerange, n_order
from math import factorial, prod
x=2
tested=set()
for k in range(2,304):
    m=3**k
    good=[y for y in (x,x+m//3,x+2*m//3)
          if (pow(-2,y*y,3*m)+pow(-2,y,3*m)-2)%(3*m)==0]
    assert len(good)==1
    x=good[0]
    if x>=3**300:break
    if x>=5 and x%2:
        tested.add(x)
assert x>=3**300
print("Odd representatives tested:",len(tested))
print("Passing base-3 Wieferich congruence:",[p for p in sorted(tested) if pow(3,p-1,p*p)==1])
count=0
for p in primerange(5,350):
    for d in (p,p*p):
        U=min(p,int(n_order(3,d)))
        seen=set()
        for i in range(U):
            B=pow(3,-i,d)
            assert B not in seen
            seen.add(B)
        assert prod(seen)>=factorial(U)
        count+=U
print("Distinct least residues tested:",count)
