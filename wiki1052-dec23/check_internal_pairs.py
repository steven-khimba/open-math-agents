from itertools import product
from collections import Counter
from math import comb
from sympy import factorint, primerange, isprime
counts=Counter()
for x in (1,2,3,4):
    dest=[(t,(x*2**t-1)%5) for t in (1,3) if (x*2**t-1)%5]
    assert all(v!=4 for _,v in dest)
    if x!=4: assert all(y>x or (y==x and t==x) for t,y in dest)
    counts['states']+=1
for n in range(1,13):
    words=set()
    for x in range(1,15):
        if x%3==0 or x%5==0:continue
        todo=[(x,())]
        for j in range(n):
            todo=[(y,w+(t,)) for z,w in todo for t in range(1,5)
                  if (y:=(z*2**t-1)%15)%3 and y%5]
        for z,w in todo:
            words.add(w)
            assert all(t in (1,3) for t in w[1:])
            assert sum(i!=j for i,j in zip(w[1:],w[2:]))<=3
    assert len(words)<=16*(n+1)**2
    counts['short pure words']+=len(words)
for q in primerange(3,350):
    for e in range(1,10):
        x=q**e
        t=((x+1)&-(x+1)).bit_length()-1
        v=(x+1)>>t
        if q<=2**t or v==1 or len(factorint(v))!=1:continue
        assert e&(e-1)==0
        if x%8 in (3,5,7): assert e==1
        counts['large base links']+=1
for t,s in product(range(9,18,2), range(1,15,2)):
    if (t-s)%4:continue
    for q in primerange(3,5000):
        p=(q<<t)-1
        y=(p<<s)-1
        if isprime(p) and isprime(y):
            assert p%8==7 and y%8 in (3,5,7)
            counts['prime pairs']+=1
for L in range(1,13):
    by=Counter()
    def visit(cost,runs,last):
        by[runs]+=1
        for t in range(1,L-cost+1):
            visit(cost+t,runs+(last!=t),t)
    visit(0,0,0)
    for k,m in by.items():
        assert m<=comb(L,k)**2
        counts['run codes']+=1
print(dict(counts))
