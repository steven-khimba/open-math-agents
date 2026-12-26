"""Small exact checks for SeedDispersion.md, including arbitrary lifts."""
from math import prod
from collections import Counter
from fractions import Fraction as Q
from sympy import divisors, factorint, n_order, mobius, totient
stats=Counter()
def v2(x):
    return int(x & -x).bit_length()-1
def odd(x):
    return x>>v2(x)
for a in range(3,121):
    Y=2**a+1
    fac=factorint(Y)
    for c in divisors(odd(a)):
        if c==1:continue
        b=a//c
        B=2**b
        qs=[q for q in fac if n_order(B,q)==2*c]
        if not qs:continue
        F=prod(Q(B**d+1)**int(mobius(c//d)) for d in divisors(c))
        N=b*int(totient(c))
        P=prod(q**fac[q] for q in qs)
        assert F.denominator==1 and F%P==0 and c%(F//P)==0
        assert abs(F/2**N-1)<=Q(4,2**b)
        stats['layers']+=1
        stats['loss']+=F>P
        for lift in (0,1,2):
            X=sorted(q**(fac[q]+lift) for q in qs)
            V=prod(X)//P
            assert all(int(n_order(2,q))//2>=c and a%(int(n_order(2,q))//2)==0 for q in qs)
            assert all(v2(x+1)<=2 for x in X)
            R=Q(prod(x+1 for x in X)*(F//P),V*2**N)
            U=prod(Q(x+1,x) for x in X)
            assert R==U*F/2**N
            if len(factorint(c))==1 and next(iter(factorint(c)))==c:
                assert R*Q(B+1,B)==U*Q(Y,Y-1)
                stats['prime']+=1
            if N>sum(v2(x+1) for x in X):
                for i in range(len(X)+1):
                    prefix=prod((Q(x+1,x) for x in X[:i]),start=Q(1))
                    assert R!=prefix and R*Q(B+1,B)!=prefix
                    stats['prefix']+=1
print(dict(stats))
