"""Model every odd prime as a possible stopping vertex and test all cuts."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from collections import Counter
from sympy import factorint, divisors, n_order, mobius, totient

stats=Counter()
def groups(p,e,b,S):
    B=p**b
    c=e//b
    D=divisors(c)
    M=dict.fromkeys(D,1)
    J=dict.fromkeys(D,1)
    roots={d:[] for d in D}
    for q,j in factorint(B**c+1).items():
        d=1 if q==2 else int(n_order(B,q))//2
        if q in S: J[d]*=int(q**j)
        elif q==2: M[d]*=int(q**j)
        else: roots[d].append(int(q**j))
    free=0
    for d in D:
        F=prod(Q(B**t+1)**int(mobius(d//t)) for t in divisors(d))
        ratio=M[d]*J[d]*prod(roots[d])/F
        assert ratio.numerator*ratio.denominator<=c
        N=b*int(totient(d))
        P=Q(1)
        prefixes=[]
        for x in sorted(roots[d]):
            prefixes.append(P)
            P*=Q(x+1,x)
            for q,v in factorint(x+1).items():
                if q in S: J[d]*=int(q**v)
                else: M[d]*=int(q**v)
        R=Q(M[d]*J[d],p**N)/ratio
        assert R==P*F/p**N
        assert R not in prefixes+[P]
        assert M[d]>=2**len(roots[d])
        if M[d]==1:
            assert J[d]>1
            free+=1
        stats['layers']+=1
        stats['corrected']+=ratio!=1
        stats['zero']+=M[d]==1
        stats['prefixes']+=len(prefixes)+1
    assert free<len(S)

S={3,5,7,11,13,17,19}
for p in S:
    for e in range(1,34):
        if (p**e).bit_length()>75:continue
        for b in divisors(e):
            if (e//b)%2:
                for T in (S,{p},{p,3,5}):groups(p,e,b,T)

# Actual cancellation on known unitary perfect numbers.
for n in (6,60,90,87360,146361946186458562560000):
    X={p:int(p**v) for p,v in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    edge={p:{q:int(q**v) for q,v in factorint(x+1).items()} for p,x in X.items()}
    for k in range(1,len(X)):
        for S in combinations(set(X)-{2},k):
            I=prod(x for p in X if p not in S for q,x in edge[p].items() if q in S)
            M=prod(x for p in S for q,x in edge[p].items() if q not in S)
            assert I<M<2*I
            assert Q(M,I)==prod(Q(X[p]+1,X[p]) for p in S)
            stats['cuts']+=1
print(dict(stats))
