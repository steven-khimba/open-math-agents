"""Independent finite checks of the ledger and the residue implication."""
from fractions import Fraction
from math import prod
from sympy import factorint, primerange

for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    a=f[2]
    Q={p:p**e for p,e in f.items()}
    assert prod(x+1 for x in Q.values())==2*n
    S=set(factorint(2**a+1))
    T=set(f)-S-{2}
    R={r for r in T if all((Q[q]+1)%r for q in S)}
    def abundance(U):
        return prod(Fraction(Q[p]+1,Q[p]) for p in U)
    def binary(U):
        return prod((Q[p]+1)&-(Q[p]+1) for p in U)
    V=Fraction(prod(Q[q] for q in S),2**a+1)
    Z=prod(l**b for p in T for l,b in factorint(Q[p]+1).items() if l!=2 and l not in R)
    W=prod(Q[r]+1 for r in R)//binary(R)
    assert V.denominator==1
    assert n*binary(S)*abundance(T)*abundance(R)==2**(2*a+1)*binary(R)*(2**a+1)*V*Z*W
    print(n, 'R', sorted(R), 'W', W)
count=0
for y in primerange(3,100):
    for d in range(1,8):
        for r in factorint(y**d+1):
            if r==2: continue
            for m in (1,2,5):
                for j in range(-5,6):
                    z=Fraction(r+1)**m*Fraction(y)**j
                    w=z**(2*d)-1
                    assert w and w.numerator%r==0 and w.denominator%r
                    count+=1
print(count,'residue checks passed')
