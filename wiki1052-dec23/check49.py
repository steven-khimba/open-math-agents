"""Check order bookkeeping, companion routing and divisor bands."""
from collections import Counter
from math import prod
from sympy import factorint, divisors, totient, n_order, primerange, cyclotomic_poly, Symbol
if not __debug__: raise RuntimeError("Enable assertions")
X=Symbol('X')
levels=links=hits=0
for n in [6,60,90,87360,146361946186458562560000]:
    f=factorint(n)
    a=f[2]
    blocks={p**e:p for p,e in f.items() if p!=2}
    starts=[x for x in blocks if (x+1)//2 not in blocks]
    ends={}
    for x in starts:
        y=x
        while 2*y-1 in blocks: y=2*y-1
        ends[blocks[y]]=x
    for p,x in ends.items():
        if 2*p-1 in starts:
            assert f[p]>=2
            q,= [z for z,w in ends.items() if w==2*p-1]
            ratio=(q**f[q]-1)//(p-1)
            assert ratio*(p-1)==q**f[q]-1 and ratio & (ratio-1)==0
            links+=1
    for p,e in factorint(2**a+1).items():
        assert p in ends and e<=f[p]
        hits+=1
for d in range(1,111):
    C=int(cyclotomic_poly(2*d,X).subs(X,2))
    E=prod(p**e for p,e in factorint(C).items() if n_order(2,p)==2*d)
    assert (2**d+1)%C==0 and (2*d)%(C//E)==0
    assert abs(C.bit_length()-1-int(totient(2*d)))<=2
    levels+=1
print(levels,'order levels,',hits,'binary seed occurrences,',links,'companion arrows')
for P,k in [(101,12),(10007,16),(1000003,18)]:
    primes=list(primerange(P,2*P))[:k]
    values=[1]
    for r in primes: values += [v*(r-1) for v in values]
    bands=Counter(x.bit_length() for x in values)
    assert sum(bands.values())==2**k
    assert max(bands.values())>=2**k/(k+1)
    print(P,k,'primes, largest dyadic totient band',max(bands.values()),'of',2**k)
separations=0
for d in range(2,111):
    for e in divisors(d):
        if e==d or (d//e)%2==0: continue
        for r in factorint(d//e):
            C,rem=divmod(2**d+1,2**(d//r)+1)
            assert rem==0 and (C-r)%(2**e+1)==0
            for q in factorint(2**d+1):
                if n_order(2,q)==2*d: assert C%q==0
            separations+=1
print(separations,'nested-level separator checks')
