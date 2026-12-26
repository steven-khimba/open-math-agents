"""Finite controls for the affine tail, prime refund and odd factor split."""
from math import gcd,prod
from itertools import product
from sympy import factorint, Poly, symbols
from collections import Counter
counts=Counter()
for p in (3,5,7,11,13,17,19,23,29,31):
    for f in (3,5,7,9,15):
        quotient=(p**f+1)//(p+1)
        assert quotient%2 and f%gcd(quotient,p+1)==0
        for r,j in factorint(p**f+1).items():
            if r==2: continue
            if quotient%r==0 and (p+1)%r==0:
                assert r**factorint(quotient)[r]==r**factorint(f)[r]
                counts['overlap']+=1
            if (p+1)%r: assert quotient%r**j==0
            counts['odd edge']+=1
        for y in range(-19,20):
            assert sum((-y)**i for i in range(f))>0
            counts['positive quotient']+=1
    for f,j,m in product(range(2,7),range(8),range(1,38)):
        z=m*p**j
        r=prod(q for q in factorint(z) if q!=p)
        g=gcd(p**f,z)
        assert g*r<=z
        assert (p**f//g>p*r) or (p**f<=p*z)
        counts['refund']+=1
t,z=symbols('t z')
for i,j,h in product(range(4),repeat=3):
    for tail in (1,2-t,3*t-2,1-7*t+8*t**2):
        for root,side in [(3*t**i*(5*t**j*z-1)*(7*t**h-1)-1, h),
                          (3*t**i*(5*t**j*(7*t**h-1)*z-1)-1,h)]:
            if not (i or j or h): continue
            a=root.diff(z)
            b=-root.subs(z,0)
            assert (root-(a*z-b)).expand()==0
            q=Poly(root.subs(z,tail),t)
            assert q.eval(1)>0 and q.count_roots(0,1)>0
            counts['tail zeros']+=1
print(dict(counts))
