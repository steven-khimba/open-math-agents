"""Finite tests for cyclotomic signs, star accounting and local prices."""
from fractions import Fraction
from itertools import combinations,product
from math import prod
from collections import Counter
from sympy import factorint,divisors,mobius,totient,n_order
C=Counter()
def v2(n):
    assert n
    return (n&-n).bit_length()-1
def layer(k,d):
    return int(prod(Fraction(2**(k*j)+1)**int(mobius(d//j)) for j in divisors(d)))
for k in (1,2,4,8,16):
    for d in range(1,360,2):
        F=layer(k,d)
        g=k*d//prod(factorint(d))
        assert v2(F-1)==g
        if g>=4:
            if len(factorint(d))%2:
                assert (F-1+2**g-2**(2*g))%2**(2*g+2)==0
            else:
                assert (F-1-2**g)%2**(g+2)==0
        C['cyclotomic']+=1
# Different placements of the two smallest indices, including the same row.
for indices in combinations(range(3,30,2),6):
    for split in (2,4,6):
        groups=[indices[:split],indices[split:]]
        P=prod(2*prod(2**j-1 for j in part)-1 for part in groups if part)
        i,j=indices[:2]
        assert (P-1+2**(i+1)+2**(j+1))%2**(j+3)==0
        C['two digits']+=1
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    a=f[2]
    k=2**v2(a)
    Y=2**a+1
    S=set(factorint(Y))
    X={p:p**e for p,e in f.items() if p!=2}
    h={p:(x+1)>>v2(x+1) for p,x in X.items()}
    J=prod(X[p] for p in S)//Y
    H=prod(h[p] for p in set(X)-S)
    assert Fraction(n,8**a)==Fraction(J*H,2**sum(v2(X[p]+1) for p in S))*Fraction(Y,2**a)**2*prod(Fraction(X[p]+1,X[p]) for p in S)
    for d in divisors(a//k):
        F=layer(k,d)
        N=k*int(totient(d))
        roots={p for p in S if int(n_order(2**k,p))==2*d}
        leaves={p for p in set(X)-S if f[p]==1 and any(h[q]%p==0 for q in roots)}
        group=roots|leaves
        V=prod(h[p] for p in group)//prod(leaves)
        A=prod(Fraction(X[p]+1,X[p]) for p in group)
        assert A*Fraction(F,2**N)==Fraction(2)**(sum(v2(X[p]+1) for p in group)-N)*F*V/prod(X[p] for p in roots)
        C['actual groups']+=1
for p,e in product(range(3,301,2),range(2,31)):
    t=v2(p**e+1)
    assert p**(2*e)>=2**(3*t)
    assert (p+1)%2**t==0
    C['price']+=1
print(C)
