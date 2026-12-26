"""Finite arithmetic checks only. Run with python3 check_mersenne_determinant.py."""
from collections import defaultdict
from math import prod, factorial
from sympy import Matrix, primerange, isprime, n_order
from itertools import combinations, islice

X = 180
counts = [0,0,0]
checks = 0
for r, s in [(3,2),(5,2),(7,2),(2,3),(2,5),(3,5),(5,3),(11,2)]:
    rows = []
    actual = defaultdict(set)
    predicted = defaultdict(set)
    for k in range(1,14):
        for m in range(1,90):
            q=m*s**k-1
            if m%s==0 or q==r or q<3 or not isprime(q):
                continue
            order=int(n_order(r,q))
            if order%2==0:
                d=order//2
                for e in range(d,X+1,2*d):
                    predicted[e].add(q)
                if d<=45:
                    rows.append((q,k,d))
            for e in range(1,X+1):
                if pow(r,e,q)==q-1:
                    actual[e].add(q)
            checks+=1
    assert actual==predicted
    for D in range(1,4):
        N=2*D+1
        for pts in islice(combinations(rows,N),12):
            cols=[(i,j) for i in range(D+1) for j in range(2) if i+j]
            mat=Matrix([[(q+1)**i*r**(2*d*j)-1 for i,j in cols] for q,k,d in pts])
            det=abs(int(mat.det()))
            k0=min(k for q,k,d in pts)
            d0=min(d for q,k,d in pts)
            fixed=s**(D*D*k0)*r**(2*D*d0)
            assert det%(fixed*prod(q for q,k,d in pts))==0
            assert det<=factorial(N)*max(q+1 for q,k,d in pts)**(D*(D+1))*r**(2*(D+1)*max(d for q,k,d in pts))
            counts[D-1]+=bool(det)
assert all(counts)
print('Direct divisibility against half-order prediction:',checks,'prime/base cases x',X,'exponents')
print('Nonzero determinants passing both bounds for N=3,5,7:',counts)
bands=0
for b in range(24,181):
    Y=2**b
    for c in range((2*b+2)//3,b+2):
        K=2**c
        D=(100*Y+K-1)//K
        N=2*D+1
        assert 97*(D+1)*K>100*(4*Y+N+N*N.bit_length())
        bands+=1
print('Dyadic bands passing the stronger varying-cofactor margin:',bands)
