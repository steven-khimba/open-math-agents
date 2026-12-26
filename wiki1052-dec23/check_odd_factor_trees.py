from itertools import product
from collections import Counter
from sympy import factorint
from fractions import Fraction
counts=Counter()
for w in range(3,202,2):
    for l in (3,5,7):
        full=w**l+1
        for p,f in factorint(full).items():
            if (w+1)%p: continue
            e=0
            x=w+1
            while x%p==0:
                x//=p
                e+=1
            assert e==f-(p==l)
            counts['splits']+=1
            counts['partial']+=int(e<f)
        fl=list(factorint(full).items())
        for mask in range(1<<len(fl)):
            if mask>127: break
            c=full
            selected=1
            loss=1
            for i,(p,f) in enumerate(fl):
                if p==2 or not (mask>>i)&1: continue
                c//=p**f
                if (w+1)%p==0:
                    selected*=p**f
                    if p==l: loss*=l
            o=Fraction((w+1)*loss,selected)
            assert o.denominator==1 and c%o.numerator==0
            counts['factorisations']+=1
for k in range(2,6):
    for h in product(range(1,7),repeat=k):
        a=41
        m=3
        d=min(range(1,m**(k-1)+1),key=lambda d:max(abs(d*t-a*round(d*t/a)) for t in h[1:]))
        u=[round(d*t/a) for t in h[1:]]
        assert max(abs(d*t-a*r) for t,r in zip(h[1:],u))<=a/m
        signs=[(-1)**i for i in range(k-1)]
        r=abs(h[0]-sum(t*s for t,s in zip(h[1:],signs)))
        n=max(0,sum(t*s for t,s in zip(u,signs)))
        assert m*abs(d*h[0]-a*n)<=m*d*r+(k-1)*a
        counts['reconstructions']+=1
print(dict(counts))
