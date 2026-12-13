"""Upper envelopes for two remaining quotient coordinates after removing a large one."""
from fractions import Fraction as F
from math import prod

# 37 represents an arbitrary prime at least 37.
bases = (3,5,7,11,13,17,19,23,29,31,37)
def envelope(b,c,e):
    # b has growing exponent. c has exponent e, or at least 3 if e=3.
    # Enumerate small monomials exactly. The remainder is bounded geometrically.
    tail = F(b,b-1)*F(c,c-1)
    best = {}
    for i in range(10 if b<37 else 1):
        for j in range(10 if c<37 else 1):
            d=b**i*c**j
            tail -= F(1,d)
            if j>e and e<3: continue
            for scale in (2,4):
                x = scale*d-1
                if x<3 or any(p<37 and x%p==0 for p in (b,c)): continue
                p=next((v for v in range(2,min(x,100)+1) if x%v==0),None)
                if p is not None:
                    y=x
                    while y%p==0: y//=p
                    if y>1: continue
                else: p=x
                best[p]=min(best.get(p,x),x)
    # sum of 1/(2d-1)+1/(4d-1) <= 1/d for d>=3
    assert 0<=tail<1
    return (1+F(1,c**e))*prod(1+F(1,x) for x in best.values())/(1-tail)

if __name__=='__main__':
    rows=sorted((envelope(b,c,e),b,c,e) for b in bases for c in bases
                if b!=c or b==37 for e in (1,2,3))
    assert len(rows)==333 and rows[-1][0]<F(99,50)
    print(len(rows),rows[-1][1:],float(rows[-1][0]))
    # For a >= 1024, t_q >= a/6, q >= 2^170-1 and at most six outside rows use q.
    assert F(99,50)*(1+F(1,3**6))*(1+F(1,2**170-1))**7*(1+F(1,2**1024)) < 2
