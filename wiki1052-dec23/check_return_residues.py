"""Small examples of individual pole bookkeeping, no asymptotic exclusions."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from sympy import factorint

def val(x,p):
    def order(n):
        assert n
        k=0
        while n%p==0:
            k+=1
            n//=p
        return k
    return order(x.numerator)-order(x.denominator)

counts=Counter()
for a in range(2,32):
    for q in factorint(2**a+1):
        for b in (1,2,3):
            rs=sorted(r for r in factorint(q**b+1) if r%2)[:3]
            for ds in product(range(-2,3),repeat=len(rs)):
                if not any(ds):
                    continue
                U=prod(Fraction(r)**d for d,r in zip(ds,rs))
                s=(-1)**(sum(ds)%2)
                assert U!=s and val(U,q)==0
                t=min(val(r+1,2) for r,d in zip(rs,ds) if d)
                assert val(U-s,2)>=t
                # Synthetic test of a simple linear relation at q.
                w=U.numerator*pow(U.denominator,-1,q)%q
                if U==w:
                    w+=q
                A=Fraction(2**t,q)
                assert val(A,q)==-1 and val(A,2)==t
                assert val(U-w,q)>=1 and val(U*A/(U-w),q)<=-2
                counts['signed products']+=1
                if sum(d!=0 for d in ds)>1:
                    counts['mixed products']+=1
                if min(ds)<0:
                    counts['with inverse']+=1
print(dict(counts))
