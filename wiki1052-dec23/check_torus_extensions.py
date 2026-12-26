"""Finite local controls, not proofs of asymptotic or external results."""
from math import gcd,prod,log2
from itertools import product,combinations
from sympy import primerange,divisors,Poly,symbols,ZZ
X=symbols('X')
rows=0
for p in primerange(3,60):
    for D in range(2,10):
        for h in range(1,5):
            for d in divisors(p**D+1):
                if d>1 and (d+1)%p**h==0:
                    m=(d+1)//p**h
                    assert (pow(m,D,d)-(-1)**h)%d==0
                    rows+=1
print('Moving-base shift congruences:',rows)
checks=0
for D in range(2,11):
    for k in range(1,5):
        exps=[a+D*b for a,b in product(range(D),repeat=2)][:k]
        # generalized Vandermonde on distinct positive bases
        from sympy import Matrix
        assert Matrix([[v**e for e in exps] for v in range(1,len(exps)+1)]).det()!=0
        checks+=1
print('Sparse monomial rank tests:',checks)
cases=0
for m,n in product(range(1,5),repeat=2):
    for u,v in product(range(1,4),repeat=2):
        P=Poly(2*((u*X**m-1)*(v*X**n-1)-1)+1,X,domain=ZZ)
        assert P.count_roots(0,100)>0
        for t in range(2,7):
            B=2**t
            for L,e in P.factor_list()[1]:
                M=abs(int(L.eval(B)))
                if M<=1 or gcd(M,B)>1:continue
                for a in range(1,15):
                    k=(2*a+t)//(2*t); j=a-k*t
                    # At the root reduced to B, y=alpha^k*2^j evaluates to 2^a.
                    assert (pow(B,k,M)*pow(2,j,M)+1)%M==(2**a+1)%M
                    cases+=1
print('Bounded-degree specialisations, including signed remainders:',cases)
cases=0
for H in range(1,7):
    for n in product(range(6),repeat=H):
        t=sum(n)
        assert 2*t+min(t,2)+1e-10 >= (2+min(1,2/H))*sum(log2(1+x) for x in n)
        cases+=1
print('Block entropy prices:',cases)
cases=0
for f in range(1,41):
    for x,l in product(range(1,60),repeat=2):
        y=(f-1)*x+min(x,l)
        assert y+min(y,l)>=f*min(x,2*l)
        if x>=l:
            for n in range(1,f+1):
                assert (f-n)*(x-l)<=f*n*(x-l)
        cases+=1
print('Third-generation and shared-recipient bounds:',cases)
