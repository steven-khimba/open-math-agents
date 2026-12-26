"""Exact controls for return width and for the periodicity argument."""
from collections import Counter
from itertools import product, combinations
from math import prod, gcd
from fractions import Fraction as Q
from sympy import factorint, n_order

stats=Counter()

def inspect(X, e, p, parent):
    paths={p:()}
    for _ in X:
        for q,v in parent.items():
            if v in paths:
                assert q not in paths[v]
                paths[q]=paths[v]+(q,)
    reached=set(paths)-{p}
    marked={q for q in reached if (q,p) in e}
    leaves={q for q in marked if not any(q in paths[v] for v in marked-{q})}
    assert all(any(v in paths[q] for q in leaves) for v in marked)
    budget=prod(X[q]//e[v,q] for q,v in parent.items())
    I=prod(X[q]//e[parent[q],q] for q in reached)
    CO=prod(X[v]+1 for v in reached|{p})//prod(e[parent[q],q] for q in reached)//prod(e[q,p] for q in marked)
    assert I<=budget and CO<=2*X[2]*budget
    assert X[p]*I*prod(X[v]+1 for v in reached|{p})==CO*prod(e[q,p] for q in marked)*prod(X[v] for v in reached|{p})
    stats['parent selections']+=1
    stats['selections with partial inputs']+=I>1
    stats['selections with multiple terminal returns']+=len(leaves)>1
    if not leaves: assert X[p]<CO
    for size in range(len(marked)+1):
        for marks in combinations(marked,size):
            kept={v for q in marks for v in paths[q]}
            i=prod(X[q]//e[parent[q],q] for q in kept)
            out=Q(prod(X[v]+1 for v in kept|{p}),prod(e[parent[q],q] for q in kept)*prod(e[q,p] for q in marks))
            assert out.denominator==1
            rest=X[p]//prod(e[q,p] for q in marks)
            assert rest*i<out<=2*rest*i and 2**(len(kept)+1)<=out
            stats['trimmed selections']+=1
            stats['trimmed with multiple marks']+=size>=2

def path_test(X, e, path):
    a=X[2].bit_length()-1
    C=(X[2]+1)//e[2,path[0]]
    A=1
    u=a
    D=1
    prev=2
    for j,q in enumerate(path):
        I=X[q]//e[prev,q]
        A*=I
        D*=I
        assert D==C*X[q]-A*Q(2)**u and 0<D<=A*C
        t=((X[q]+1)&-(X[q]+1)).bit_length()-1
        assert u>=0 and (D+C)%2**min(t,u)==0
        if u>=0 and D<=C:
            assert X[q]==(A<<u)//C+1
            for b in range(1,min(t,u+1)):
                assert (A<<(u-b))//C+1==(X[q]+1)>>b
                stats['skipped even positions']+=1
            stats['rounding rows']+=1
        P=e[q,path[j+1]] if j+1<len(path) else 1
        O=(X[q]+1)//(P<<t)
        D=Q(D+C,2**t)
        C*=O
        u-=t
        prev=q
    assert u>=-1 and A<=2*C and C<=A*2**(u+1)
    assert D==C-A*Q(2)**u
    stats['binary paths']+=1
    stats['paths with extra inputs']+=A>1

for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**h) for q,h in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    edge={(q,int(r)):int(r**h) for q,x in X.items() for r,h in factorint(x+1).items()}
    for p in set(X)-{2}:
        qs=sorted(set(X)-{2,p})
        for sources in product(*[[v for v in X if (v,q) in edge] for q in qs]):
            inspect(X,edge,p,dict(zip(qs,sources)))
    def follow(v,path):
        if path: path_test(X,edge,path)
        for q in X:
            if q!=2 and q not in path and (v,q) in edge: follow(q,path+[q])
    follow(2,[])

print('actual examples',dict(stats))
stats.clear()
for A in range(1,202,2):
    for C in range(1,202,2):
        def f(u): return (A<<u)//C+1
        u=1
        while A<<u < 2*C: u+=1
        h=u
        while f(h)%2==0:
            assert f(h+1)==2*f(h) or f(h+1)==2*f(h)-1
            h+=1
        assert 2**(h-u)<=2*C and 3<=f(h)<=8*(A+C)
        r=int(min(factorint(f(h))))
        period=int(n_order(2,C*r))
        assert period<=C*r
        # Work modulo 2Cr to check composite Cr and large periods.
        def residue(b): return (A*pow(2,b,2*C*r)%(2*C*r))//C+1
        assert residue(h)==residue(h+period)==residue(h+2*period)==r
        b,c=A//gcd(A,C),C//gcd(A,C)
        N=3*c//gcd(b,3*c)
        order=int(n_order(2,N)) if N>1 else 1
        exact=int(n_order(2,c*r))
        assert exact<=order*r
        if b<c:
            s=(f(h)+1).bit_length()-1
            assert 2**s-1==f(h) and exact<=c*s
            if c%r:
                assert exact<=order*s
            if s%2==0:
                assert r==3 and exact<=3*order
            if c%r==0 and s%2==1:
                stats['shared odd order factor']+=1
        else:
            assert f(h)<=8*b
        for u1 in range(1,20):
            j=b*pow(2,u1-1,3*c)%(3*c)
            assert (2*c<=2*j<3*c)==(f(u1)%6==3)
            stats['arc membership tests']+=1
        stats['odd ratios']+=1
        stats['noncoprime ratios']+=gcd(A,C)>1
        stats['r divides C']+=C%r==0
        stats['delayed odd witness']+=h>u
print('period tests',dict(stats))
