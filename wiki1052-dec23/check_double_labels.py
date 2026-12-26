"""Synthetic whole paths and small modular collisions. Run with assertions."""
from fractions import Fraction
from itertools import product
from math import gcd
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()
for p in (2,3,5,7):
    starts, ends = {}, {}
    for length in range(4):
        for word in product((2,4,6,8),repeat=length):
            P,R=1,2
            for o in word:
                P*=o
                R+=P
            for u in range(1,24):
                if gcd(u,p)>1 or (p!=2 and u%2):continue
                for h in range(1,10):
                    terminal=u*p**h
                    if terminal<4:continue
                    X=terminal-1
                    for o in reversed(word):X=o*X-1
                    A,E=P*u,R-1
                    z=Fraction(A*p**h,R)
                    w,g=divmod(R,z.denominator)
                    assert g==0 and w<=2*P and (A*p**h)%w==0
                    assert X==1+(z.numerator-z.denominator)*w
                    assert starts.setdefault((z,w),X)==X
                    assert ends.setdefault((z,u),terminal)==terminal
                    counts["synthetic paths"]+=1
                    if X>5000:continue
                    y=1
                    for a in range(1,65):
                        y=y*p%X
                        if y!=X-1:continue
                        k,r=divmod(a,h)
                        assert (p**r*E**k+A**k)%X==0
                        assert (E**(k+1)+p**(h-r)*A**(k+1))%X==0
                        counts["rounding pairs"]+=1
                        if r: counts["nonzero remainder"]+=1
assert counts["nonzero remainder"]>0
print(dict(counts))
