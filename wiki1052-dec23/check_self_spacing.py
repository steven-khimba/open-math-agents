from collections import defaultdict
from math import log
from sympy import factorint, primerange, n_order
samples=collisions=exceptions=pairs=0
for p in primerange(3,100):
    for e in range(1,1+int(90/log(p))):
        groups=defaultdict(list)
        for q,f in factorint(p**e+1).items():
            X=int(q**f)
            h,u=0,X+1
            while u%p==0:
                u//=p
                h+=1
            if q==2:
                assert p**h<=3
                continue
            samples+=1
            d=int(n_order(p,q))//2
            assert X%(2*d)==1 and e%d==0 and (e//d)%2
            if pow(p,d,X)!=X-1:
                assert e%q==0
                exceptions+=1
                continue
            groups[d].append((h,u))
            if not h: continue
            collisions+=1
            k=(2*d+h)//(2*h)
            r=d-k*h
            z=p**r+u**k if r>=0 else 1+p**(-r)*u**k
            assert z%X==0
            assert h*h*log(p)<=4*d*log(u)
        for d,values in groups.items():
            for i,(h,u) in enumerate(sorted(values)):
                for j,v in sorted(values)[:i]:
                    assert (u*p**(h-j)-v)%d==0
                    assert max(u*p**(h-j),v)>=d
                    pairs+=1
print('Odd prime powers',samples,'positive returns checked',collisions,'order lifts',exceptions,'spacing pairs',pairs)
assert min(samples,collisions,exceptions,pairs)>0
