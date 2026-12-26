"""Finite checks for Tail35 cuts and the exceptional trinomial calculation."""
from fractions import Fraction
from math import prod
from sympy import factorint, Poly, symbols, gcd
from itertools import product
Z=symbols('Z')
cases=0
for u,v,b,c,m in product(range(1,6),range(2,10),range(-1,4),range(-1,4),(1,3,5)):
    if u>=v:continue
    P=Poly(1-Fraction(2)**b*Z**u+m*Fraction(2)**c*Z**v,Z,domain='QQ')
    repeated=gcd(P,P.diff()).degree()
    # Every root multiple forces a square of a binomial.
    assert (2*repeated>=v)==(v==2*u and m==1 and 2*b==c+2)
    cases+=1
print(cases,'trinomial tests')
cuts=0
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    ev=2**f[2]
    blocks={p**e:p for p,e in f.items() if p!=2}
    rows=[]
    for x in sorted(blocks):
        if (x+1)//2 in blocks:continue
        h=0
        y=x
        while 2*y-1 in blocks:
            y=2*y-1
            h+=1
        rows.append((blocks[y],x,y,h))
    rows.sort(reverse=True)
    for i,(Q,*_) in enumerate(rows):
        keep=[Fraction((x+1)<<h,y) for p,x,y,h in rows if p<Q and x+1<Q]
        if ev+1<Q:keep.append(Fraction(ev+1,ev))
        P=prod(keep,start=Fraction(1))
        assert P<2
        support=set(factorint(P.numerator*P.denominator))-{2}
        assert support<={r[0] for r in rows[i+1:]}
        cuts+=1
    print(n,'end primes',[r[0] for r in rows])
print(cuts,'cut support tests')
