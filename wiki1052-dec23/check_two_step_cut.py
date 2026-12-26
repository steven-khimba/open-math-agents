from itertools import combinations
from math import prod
from fractions import Fraction
from sympy import factorint, primerange, n_order

def valuation(n,p):
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k

def subsets(L):
    for k in range(len(L)+1):
        yield from combinations(L,k)

def count(r,e,J):
    P=r**e+1
    output=factorint(P)
    d={int(q):int(n_order(r,q))//2 for q in output if q!=2}
    M=prod(q**output[q] for q in d if all(d[q]%t==0 for t in J))
    reconstructed=Fraction(1)
    for I in subsets(J):
        m=prod(t**valuation(e,t) for t in I)
        R=r**(e//m)+1
        R>>=valuation(R,2)
        lift=prod(q**valuation(m,q) for q in d if R%q==0)
        assert R*lift==prod(q**output[q] for q in d if all(d[q]%t for t in I))
        reconstructed*=Fraction(R*lift)**((-1)**len(I))
    assert reconstructed==M
    for q in d:
        if e%2==1 and r%4==3:
            assert pow(q,(r-1)//2,r)==1
        if r%4==1 and e%2 and d[q]%r==0:assert q%4==1
        if r==2 or e%2==0:
            assert (q+1)%8
        for t in J:
            if d[q]%t==0:assert q%t==1

tests=0
for r in primerange(2,32):
    for e in range(1,22):
        for J in subsets([t for t in factorint(e) if t!=2]):
            count(r,e,J)
            tests+=1
count(2,105,[3,5,7])
print(tests+1,'intersection and valuation tests')
cases=0
for n in (6,60,90,87360,146361946186458562560000):
    D=factorint(n)
    H={p:p**int(e) for p,e in D.items()}
    assert prod(v+1 for v in H.values())==2*n
    for G in subsets(list(D)[:5]):
        if 2 not in G:continue
        for T in subsets(G):
            B=set()
            for r in G:
                if 2 in T and r%4==3 and D[r]%2:continue
                J=[t for t in T if t!=2 and not(t==r and r%4==3 and D[r]%2)]
                if 2 in T and r%4==1 and D[r]%2:J.append(r)
                for q in D:
                    if q in G or (H[r]+1)%q:continue
                    d=int(n_order(r,q))//2
                    if all(d%t==0 for t in J):B.add(q)
            for q in B:
                assert all((H[q]+1)%t for t in T if t!=2)
                if 2 in T:assert valuation(H[q]+1,2)<=2
            cases+=1
print(cases,'cuts on the five known examples')

# Compare the order obstruction to actual prime Mersenne divisors.
from sympy import isprime
mersennes=[2**k-1 for k in primerange(2,32) if isprime(2**k-1)]
hits=suitable=0
for r in primerange(5,500):
    if r%4!=1:continue
    D=int(n_order(2,r))
    for ell in primerange(3,200):
        if int(n_order(2,ell))%D:continue
        suitable+=1
        for q in mersennes:
            if q==r or ((q-1)//2)%ell:continue
            assert pow(q,(r-1)//2,r)==1
    for q in mersennes:
        if q==r:continue
        order=int(n_order(r,q))
        if order%2:continue
        assert order%4==2
        d=order//2
        assert pow(q,(r-1)//2,r)==r-1
        assert all(int(n_order(2,ell))%D!=0 for ell in factorint(d))
        hits+=1
print(hits,'Mersenne incidences and',suitable,'suitable prime pairs')
components=0
for r in primerange(5,500):
    if r%4!=1:continue
    D=int(n_order(2,r))
    U=[p**v for p,v in factorint(D).items()]
    for q in mersennes:
        order=int(n_order(r,q))
        if order%2:continue
        d=order//2
        orders=[int(n_order(2,ell)) for ell in factorint(d)]
        assert any(not any(j%u==0 for j in orders) for u in U)
        components+=1
print(components,'order-component obstructions')
