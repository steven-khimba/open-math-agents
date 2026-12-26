"""Finite algebra tests only. No numerical claim on asymptotic thresholds."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from collections import Counter
from sympy import factorint
stats=Counter()

def test(children, multipliers, weights):
    def evaluate(t):
        values=[]
        for c,h,w in zip(children,multipliers,weights):
            values.append(h*t**w*prod(values[k] for k in c)-1)
        return values
    v=evaluate(Q(1))
    assert min(v)>0
    # In the scaled variable, propagate a sign change even with negative powers.
    lo=Q(1,64)
    assert evaluate(lo)[0]<0
    for i in ([0,1,2] if children[1] else [int(multipliers[1]<multipliers[0]),2]):
        hi=Q(1)
        if evaluate(lo)[i]>=0: lo=hi_prev
        assert evaluate(lo)[i]<0
        for _ in range(18):
            mid=(lo+hi)/2
            if evaluate(mid)[i]>0: hi=mid
            else: lo=mid
        assert evaluate(hi)[i]>0
        hi_prev=hi
    assert evaluate(lo)[-1]<=0
    stats['trees']+=1
    stats['negative']+=int(min(weights)<0)
    # Test the dominant product with -1 omitted at every growing vertex.
    T=prod(multipliers)
    assert 0<v[-1]<T
    for k in (1,2,4,9):
        z=1-v[-1]/T
        assert Q(1,v[-1])-sum(z**i for i in range(k))/T==z**k/v[-1]
        stats['expansions']+=1

for a,b,c in product(range(3,9),repeat=3):
    for w in (-1,0,1,3):
        test([(),(0,),(1,)],(Q(a),Q(b),Q(c)),(2,1,w))
        test([(),(),(0,1)],(Q(a),Q(b),Q(c)),(2,2,w))

for a in range(2,76):
    Y=2**a+1
    for p,v in factorint(Y).items():
        for k in (1,2,3):
            X=p**(k*v)
            for n in (1,4,8):
                A=Y**k//X
                assert A==Y**k*sum(Q(1,(X+1)**i) for i in range(1,n+1))+Q(A,(X+1)**n)
                stats['seed_checks']+=1
print(dict(stats))
