"""Finite joint bounds on seed factors. No unitary perfection assumed."""
from fractions import Fraction
from itertools import product
from math import prod
from sympy import factorint, isprime

def val(x):
    return (x & -x).bit_length()-1

counts=[0]*6
for a in [*range(4,161,4),192,224,256,320,384,512]:
    Y=2**a+1
    # Leave any large unfactored components intact. Only the congruence matters.
    rows=[int(p)**int(e) for p,e in factorint(Y,limit=5000).items()]
    assert prod(rows)==Y
    v=val(a)
    for extra in [False,True]:
        X=rows.copy()
        if extra:
            X[0] **= 2
        V=prod(X)//Y
        assert prod(X)==V*Y and all((x-1)%2**(v+1)==0 for x in X)
        b=len(X)
        for k in range(2,v+1):
            pairs={}
            for i,x in enumerate(X):
                for q in factorint((x+1)//2,limit=1000):
                    q=int(q)
                    if isprime(q) and val(q+1)>=k:
                        pairs.setdefault(q,i)
            primes=list(pairs)
            for flags in product([0,1],repeat=len(primes)):
                F=[q for q,z in zip(primes,flags) if z]
                Urows=[(x+1)//(2*prod(q for q in F if pairs[q]==i)) for i,x in enumerate(X)]
                U=prod(Urows)
                H=prod((q+1)>>val(q+1) for q in F)
                N=sum((q+1)>>val(q+1)>1 for q in F)
                j=sum(u>1 for u in Urows)
                L=a-b-sum(val(q+1) for q in F)
                loss=U*H-V*Fraction(2)**L
                assert all(u%2**k in [1,2**k-1] for u in Urows)
                assert U>=(2**k-1)**j and 0<loss*2**k<=U*H*(b+3+N)
                first=V==1 and any(U%(2**t-1)==0 for t in (3,5,7,13,17,19,31))
                second=L>=k and V%H and U>1
                if first or second:
                    assert U*H*(b+3+N)>=2**(2*k-2)
                for i,z in enumerate([True,b>1,F,j>1,first,second]):
                    counts[i]+=bool(z)
assert all(counts)
print('total, multiple rows, nonempty selection, multiple U_r>1, Mersenne case, H not dividing V')
print(*counts)
