"""Finite tests of the two independent parts of the argument."""
from sympy import factorint, divisors, primerange
from math import prod
from collections import Counter
c=Counter()
for a in range(1,182,2):
    factors=factorint(2**a+1)
    layers={}
    for d in divisors(a):
        if any(e>1 for e in factorint(d).values()): continue
        F=(2**d+1)//prod(x for i,x in layers.items() if d%i==0)
        layers[d]=F
        assert F%8==3
        assert any(p%8==3 and v%2 for p,v in factorint(F).items())
        c['layers']+=1
    for p in factors:
        hits=[d for d,F in layers.items() if F%p==0]
        assert len(hits)<=1+(a%p==0)
        if len(hits)==2: c['double']+=1
    R=sum(p!=3 and p%8==3 and v%2 for p,v in factors.items())
    assert R>=2**len(factorint(a))-1-2*sum(p%8==3 for p in factorint(a))
    c['seeds']+=1
    c['forced']+=R
for p in primerange(5,1200):
    if p%8!=3: continue
    for e in (1,3,5):
        h=(p**e+1)//4
        if p%3==2: assert h%3==0
        else: assert h%3==2 and any(q%3==2 for q in factorint(h))
        c['routes']+=1
for q in primerange(5,500):
    if q%3!=2: continue
    for e in range(1,50):
        assert (9 if q==5 else 1)*q**(e-1)>=(5 if q==5 else 1)*3**(e-e%2)
        c['budgets']+=1
print(dict(c))
