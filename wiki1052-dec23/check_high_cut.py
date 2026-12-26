from sympy import primerange, n_order, divisors
from collections import defaultdict
from math import log, gcd
P=list(primerange(3,4000))
rectangles=spacings=roots=0
for r in P[:120]:
    groups=defaultdict(list)
    for p in P:
        if (p+1)%r: continue
        m=p+1
        h=0
        while m%r==0:
            m//=r
            h+=1
        t=int(n_order(r,p))
        if t%2:continue
        d=t//2
        assert r**(h*h)<m**(8*d)
        assert (m//2*r**h-1)%d==0
        step=int(n_order(r,d)) if d>1 else 1
        assert r**step>=d+1
        if m==2:assert h%step==0
        for other in groups[m,d]:
            assert (h-other)%step==0
            spacings+=1
        groups[m,d].append(h)
        rectangles+=1
synthetic=0
for r in P[:10]:
    for d in range(2,80):
        if gcd(r,d)!=1:continue
        step=int(n_order(r,d))
        for m in range(2,20,2):
            hits=[h for h in range(1,101) if (m//2*pow(r,h,d)-1)%d==0]
            if len(hits)>1:
                assert all(y-x==step for x,y in zip(hits,hits[1:]))
                synthetic+=1
print('synthetic progressions with repeated hits',synthetic)
for s in P[:150]:
    for d in divisors((s-1)//2):
        matches=[r for r in [2]+P if r<s and pow(r,d,s)==s-1]
        assert len(matches)<=d
        roots+=1
print('rectangles',rectangles,'shared progression pairs',spacings,'root tests',roots)
assert pow(877,73,1753)==1752 and pow(877,73,1753**2)!=1753**2-1
print('odd exponent example verified')
