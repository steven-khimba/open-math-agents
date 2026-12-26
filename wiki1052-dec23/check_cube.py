"""Finite controls for the arithmetic ingredients in CubeGap.md."""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from sympy import primerange, factorint
stats=Counter()
for d in primerange(3,60):
    for u in range(3,500,2):
        v=(u**d+1)//(u+1)
        assert v*(u+1)==u**d+1 and gcd(v,u+1)==gcd(u+1,d)
        stats['odd factors']+=1
for z in range(3,5000,2):
    V=z*z-z+1
    assert (z+1)*V==z**3+1
    for p,e in factorint(z**3+1).items():
        y=p**e
        if y>3*(z+1):
            assert V%y==0
            stats['large powers']+=1
        if p==3:
            assert V%3==0 and V%9!=0
            stats['shared 3']+=1
s=F(1,2)
sources=[]
while 4*s<3:
    s=s*4/3
    sources.append(s)
assert sources==[F(2,3),F(8,9)]
for f in range(1,1000):
    for s in sources:
        if (f*s).denominator==1:
            assert f%9==0 or s==F(2,3)
            stats['exponent options']+=1
# Exact adversarial small systems satisfying the three equality hypotheses.
# Construct equality cases that need not satisfy the small-shift hypotheses.
for p in primerange(3,80):
    for z in range(3,125,2):
        L=p**4//z**2+1
        R=L*z**2-p**4
        if not 0<R<L: continue
        V=z*z-z+1
        for y in (V,1):
            J=V//y
            B=y//p**3+1
            D=B*p**3-y
            rem=L*z-L-R-L*J*D
            assert rem==p**3*(p-L*J*B)
            assert rem<=0 or rem>=p**3
            stats['eliminations']+=1
            assert D>=B
            stats['excluded by shift']+=1
for e in range(4,21):
    for h in range((3*e+3)//4,e+1):
        for p in (3,5,7,11,13,17,19):
            for z in range(3,181,2):
                L=p**e//z**2+1
                R=L*z**2-p**e
                if R>=L: continue
                assert p**h>=p*z and p**h-1>2*z
                V=z*z-z+1
                # All y dividing V are smaller than p^h if V<p^h.
                if V>=p**h:
                    for J in range(1,V//p**h+1):
                        if V%J: continue
                        y=V//J
                        B=y//p**h+1
                        assert B*p**h-y>=B
                stats['higher exponent bounds']+=1
print(dict(stats))
