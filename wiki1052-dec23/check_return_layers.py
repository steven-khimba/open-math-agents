"""Small exact checks of corrected root products, prefix separation and costs."""
from fractions import Fraction as Q
from math import prod
from collections import Counter
from sympy import divisors, factorint, totient, n_order, mobius

stats=Counter()
def check(p,b,c):
    B=p**b
    D=divisors(c)
    roots={d:[] for d in D}
    for q,j in factorint(B**c+1).items():
        if q!=2:
            roots[int(n_order(B,q))//2].append(int(q**j))
    correction=1
    for d in D:
        F=prod(Q(B**t+1)**int(mobius(d//t)) for t in divisors(d))
        assert F.denominator==1
        H=prod(roots[d])*(2**((B+1 & -(B+1)).bit_length()-1) if d==1 else 1)
        ratio=H/F
        correction*=ratio.numerator*ratio.denominator
        stats['moves']+=ratio!=1
        N=b*int(totient(d))
        g=b*d//prod(factorint(d))
        assert abs(F/p**N-1)<=Q(2,p**g)
        for mask in range(1<<len(roots[d])):
            xs=sorted(x for i,x in enumerate(roots[d]) if mask>>i&1)
            M=H//prod(xs)
            j=0
            for x in xs:
                y=x+1
                while y%p==0:
                    j+=1
                    y//=p
                M*=y
            A=prod((Q(x+1,x) for x in xs),start=Q(1))
            if A>=2:continue
            R=Q(M*p**j,p**N)/ratio
            assert R==A*F/p**N
            K=M*ratio.numerator*ratio.denominator
            assert K>=2 and R.denominator<=3*K
            P=Q(1)
            for i in range(len(xs)+1):
                assert P!=R
                Y=min(p**g,xs[i]) if i<len(xs) else p**g
                assert Y<=24*(len(xs)+1)*K*prod(xs[:i])
                if i<len(xs): P*=Q(xs[i]+1,xs[i])
            assert p**g <= (24*(len(xs)+1)*K)**(2**len(xs))
            stats['forests']+=1
            stats['with_returns']+=j>0
    assert correction<=c**2
    stats['decompositions']+=1
for p in (3,5,7,11,13,17,19):
    for b in range(1,11):
        for c in range(1,34,2):
            if (p**(b*c)).bit_length()<=70: check(p,b,c)
print(dict(stats))
