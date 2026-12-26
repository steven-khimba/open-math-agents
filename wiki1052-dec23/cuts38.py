"""Finite tests for the cuts and matrix argument in Dynamic38."""
from sympy import factorint, Matrix
from fractions import Fraction
from math import prod
from itertools import combinations
for n in (6,60,90,87360,146361946186458562560000):
    f={int(p):int(e) for p,e in factorint(n).items()}
    odds={p**e:p for p,e in f.items() if p!=2}
    starts=[x for x in odds if (x+1)//2 not in odds]
    rows={}
    for x in starts:
        y=x
        h=0
        while 2*y-1 in odds:
            y,h=2*y-1,h+1
        rows[odds[y]]=x,h,y,{int(q):int(e) for q,e in factorint(x+1).items()}
    def m(p,q):return rows[p][-1].get(q,0)
    count=0
    for j in range(1,len(rows)+1):
        for F in combinations(rows,j):
            I=prod(q**(f[q]-sum(m(p,q) for p in F)) for q in F)
            O=prod(q**m(p,q) for p in F for q in rows if q not in F)
            d=sum(rows[p][1]+m(p,2) for p in F)
            A=prod(Fraction((x+1)<<h,y) for x,h,y,_ in map(rows.get,F))
            assert 1<A==Fraction(O<<d,I)<2 and I>1
            L=Matrix([[f[q]*(p==q)-m(p,q) for q in F] for p in F])
            assert L.det()>0
            count+=1
    print(n,len(rows),count)
