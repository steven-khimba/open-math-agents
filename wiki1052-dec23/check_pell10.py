"""Finite tests of the Pell labels and the forest accounting, not the height inequality."""
from sympy import factorint, primerange
from math import prod
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")
def label(n):
    return prod(int(p) for p,e in factorint(n*n+1).items() if e%2)
pairs=double=0
for p in primerange(3,20000):
    d=label(p)
    for q,e in factorint(p*p+1).items():
        if q==2:
            continue
        assert d!=label(q)
        pairs+=1
        double+=e>=2
print(pairs,'ordered pairs with q dividing p^2+1,',double,'having q^2 dividing p^2+1')
prefixes=forests=unary=0
for n in (6,60,90,87360,146361946186458562560000):
    E={int(p):int(e) for p,e in factorint(n).items()}
    X={p:p**e for p,e in E.items()}
    F={p:factorint(x+1) for p,x in X.items()}
    assert prod(x+1 for x in X.values())==2*n
    odd=sorted(set(E)-{2},key=X.get)
    split={q for q in odd if sum(q in f for f in F.values())>1}
    for l in range(1,len(odd)+1):
        prefixes+=1
        V=odd[:l]
        R={p for p in V if E[p]>=2}
        child={p:set(F[p])-{2}-split for p in R}
        assert all(q in V and X[q]<X[p] and (X[p]+1)%X[q]==0 for p in R for q in child[p])
        assert sum(map(len,child.values()))==len(set().union(*child.values()))
        for j in (2,3,7):
            for i in range(len(R)+1):
                for a in combinations(R,i):
                    A=set(a)
                    if any(len(child[p]&R)<=j and not child[p]&A for p in R-A):
                        continue
                    assert len(R)*j<=2*(j+1)*len(A)
                    forests+=1
                    unary+=any(len(child[p]&R)==1 for p in R-A)
print(prefixes,'odd prefixes,',forests,'admissible marked forests,',unary,'with unmarked unary rows')
from itertools import product
synthetic=chain=large=0
for n in range(1,7):
    for parents in product(*(range(-1,i) for i in range(n))):
        child=[sum(1<<j for j,p in enumerate(parents) if p==i) for i in range(n)]
        for j in (2,3):
            for marked in range(1<<n):
                outside=[i for i in range(n) if not (marked>>i)&1]
                if any(child[i].bit_count()<=j and not child[i]&marked for i in outside):
                    continue
                assert n*j<=2*(j+1)*marked.bit_count()
                synthetic+=1
                chain+=any(child[i].bit_count()==1 for i in outside)
                large+=any(child[i].bit_count()>j for i in outside)
print(synthetic,'synthetic marked forests,',chain,'with unmarked unary rows,',large,'with unmarked high-degree rows')
from math import gcd
from sympy import Poly, symbols, sqrt
x=symbols('x')
trials=0
for d in range(1,11):
    for r in range(1,d+1):
        if gcd(r,d)!=1:
            continue
        f=Poly(x**(2*d)+(sqrt(2)-1)**(2*r),x,extension=sqrt(2))
        assert f.is_irreducible
        trials+=1
for e in range(1,25):
    f=Poly((x*x+1)**e-( -(2*sqrt(2)*x)**e ),x,extension=sqrt(2))
    assert f.degree()==2*e and f.is_sqf and f.gcd(Poly(x*(x**4-1),x,extension=sqrt(2))).degree()==0
print(trials,'Pell binomials and 24 sets of conic marks')
