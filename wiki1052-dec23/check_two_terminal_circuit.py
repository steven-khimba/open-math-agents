"""Exact controls for terminal congruences and collisions of odd shifts."""
from sympy import factorint, primerange, n_order, totient
from itertools import combinations
from collections import Counter
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
counts=Counter()
for y in primerange(3,400):
    for e in range(1,13):
        factors=factorint(y**e+1)
        terms=[int(x) for x in factors if x%4==3]
        for x in terms:
            assert e%2==1
            order=int(n_order(y,x))
            assert 2*e%order==0 and e%order!=0
            assert ((y+1)%x==0)==(order==2)
            if order>2:
                assert totient(order)>=2 and order%4==2
            counts['terminal incidences']+=1
        for x,z in combinations(terms,2):
            counts['pairs']+=1
            if (y+1)%(x*z):
                assert e>=3 and e%2==1
                counts['pairs outside y+1']+=1
            larger=max(x,z)
            repeat=x**(factors[x]-1)*z**(factors[z]-1)
            raw=y*(y**e+1)*larger*(larger+1)
            radical=1
            for p in set(factors)|set(factorint(larger+1))|{y}:
                if p!=2:
                    radical*=p
            assert raw%(radical*larger*repeat)==0
            if repeat>1:
                counts['pairs with extra copies']+=1
print(dict(counts))
