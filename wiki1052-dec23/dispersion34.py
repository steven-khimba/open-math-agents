"""Finite controls for the identities used in Dispersion34, not its geometry."""
from fractions import Fraction
from itertools import combinations
from math import prod
from sympy import factorint, isprime

def odd(t):
    return t//(t&-t)

def test(n):
    f=factorint(n)
    even=2**f[2]
    blocks={p**e:p for p,e in f.items() if p!=2}
    heads=sorted(x for x in blocks if (x+1)//2 not in blocks)
    rows=[]
    for x in heads:
        h,y=0,x
        while 2*y-1 in blocks:
            y=2*y-1
            h+=1
        assert y==1+2**h*(x-1)
        assert y+2**(h+1)-1==2**h*(x+1)
        rows.append((x,h,y,blocks[y]))
    assert (even+1)*prod(odd(x+1) for x in heads)==prod(y for x,h,y,p in rows)
    bases={p for x,h,y,p in rows}
    for x,h,y,p in rows:
        if isprime((x+1)//2) and x!=3:
            q=(x+1)//2
            assert q in bases and f[q]>=2
    rows.append((even,0,even,2))
    cnt=0
    for size in range(1,len(rows)):
        for chosen in combinations(rows,size):
            unseen=set(rows)-set(chosen)
            N=prod(2**h*(x+1) for x,h,y,p in chosen)
            D=prod(y for x,h,y,p in chosen)
            P=Fraction(N,D)
            assert P<2 and P*prod(Fraction(2**h*(x+1),y) for x,h,y,p in unseen)==2
            incoming=prod(x+1 for x,h,y,p in unseen)
            assert odd(incoming)%odd(P.denominator)==0
            assert prod(y for x,h,y,p in unseen)%odd(P.numerator)==0
            cnt+=1
    print(n,'paid',sum(not isprime((x+1)//2) for x in heads),'cuts',cnt)
    return cnt
print('total cuts',sum(test(n) for n in (6,60,90,87360,146361946186458562560000)))
