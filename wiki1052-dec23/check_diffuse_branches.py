"""Exact finite ledger and synthetic odd-output partitions. No geometric claims."""
from fractions import Fraction
from math import prod
from sympy import factorint, primerange
if not __debug__:
    raise RuntimeError('Assertions required')

def odd(x):
    return x//(x&-x)

def t(x):
    return (x&-x).bit_length()-1

def ledger(n):
    e={int(p):int(k) for p,k in factorint(n).items()}
    X={p:p**k for p,k in e.items()}
    a=e[2]
    Y=2**a+1
    assert prod(x+1 for x in X.values())==2*n
    S=set(factorint(Y))
    T=set(e)-S-{2}
    R={z for z in T if all((X[q]+1)%z for q in S)}
    c=sum(t(X[q]+1) for q in S)
    rbits=sum(t(X[q]+1) for q in R)
    V,rem=divmod(prod(X[q] for q in S),Y)
    assert rem==0
    Z,rem=divmod(prod(odd(X[q]+1) for q in T),prod(X[q] for q in R))
    assert rem==0
    W=prod(odd(X[q]+1) for q in R)
    def abundance(U):
        return prod(Fraction(X[q]+1,X[q]) for q in U)
    assert 2**(2*a+1-c+rbits)*Y*V*Z*W==n*abundance(T)*abundance(R)
    simple={z for z in R if e[z]==1 and t(z+1)>=2}
    paid={q:prod(z for z in simple if (X[q]+1)%z==0) for q in T}
    assert prod(paid.values())==prod(simple)
    waste=prod(odd(X[q]+1)//paid[q] for q in T)
    assert waste==Z*prod(X[z] for z in R-simple)
    for z in R-simple:
        assert X[z]<=4*odd(X[z]+1)**2
    assert prod(q**(e[q]-1) for q in e if q!=2)*prod(e)*2**(a-1)==n
    print(n, 'T_R',rbits,'V Z W',V,Z,W,'simple targets',sorted(simple))

for n in (6,60,90,87360,146361946186458562560000):
    ledger(n)

rows=nonempty=multi=tests=0
for y in primerange(3,1800):
    for e in range(2,10):
        X=y**e
        F=factorint(odd(X+1))
        z=sorted([int(p) for p,k in F.items() if k==1 and p%4==3],reverse=True)
        assert e%2 or not z
        rows+=1
        nonempty+=bool(z)
        multi+=len(z)>=2
        rest=prod(int(p)**int(k) for p,k in F.items() if p not in z)
        for d in range(4):
            top,tail=prod(z[:d]),prod(z[d:])
            assert top*tail*rest*2**t(X+1)==X+1
            assert top*tail==prod(2**t(p+1)-1 if odd(p+1)==1 else p for p in z)
            assert prod(p+1 for p in z[d:])==2**sum(t(p+1) for p in z[d:])*prod(odd(p+1) for p in z[d:])
            tests+=1
print(rows,'rows,',nonempty,'with eligible factors,',multi,'with multiple,',tests,'partitions')
