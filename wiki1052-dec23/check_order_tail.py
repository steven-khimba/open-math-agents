"""Exact controls for the order split and its inverse estimates."""
from collections import Counter, defaultdict
from math import prod
from fractions import Fraction
from sympy import primerange, factorint, n_order, divisors
if not __debug__: raise RuntimeError("Enable assertions")
c=Counter()
for q in primerange(2,100):
    for e in range(1,81):
        if q**e>2**64:break
        u=e
        while u%2==0:u//=2
        layers=defaultdict(list)
        for r,v in factorint(q**e+1).items():
            if r==2:continue
            d=int(n_order(q,r))//2
            assert d and e%d==0 and (e//d)%2 and (r-1)%(2*d)==0
            assert pow(q,d,r)==r-1
            layers[d].append(int(r))
            c['odd incidences']+=1
            c['extra copies']+=int(v)-1
        assert len(layers)<=len(divisors(u))
        for d,rs in layers.items():
            assert (q**d+1)%prod(rs)==0
            for y in (2, e, e*e, max(rs), max(rs)-1):
                small=[r for r in rs if r<=y]
                assert len(small)*2*d<=y
                assert prod(small)**2 <= (2*q**d)**2
                c['layer cutoffs']+=1
            c['layers']+=1
        for y in (e,e**2,4*e**2):
            for D in (1,max(1,e//2),e):
                good=[r for d,rs in layers.items() if d>=D for r in rs if r>y]
                assert y*sum((Fraction(1,r) for r in good),Fraction())<=e*q.bit_length()+1
                c['joint filters']+=1
        c['rows']+=1
print(dict(c))
for a in range(1,129):
    for q in factorint(2**a+1):
        assert q%8!=7
        for e in range(1,7):
            successor=q**e+1
            assert successor%(4 if a%4==0 else 8)!=0
            c['seed checks']+=1
print('Binary seed valuation checks:',c['seed checks'])
