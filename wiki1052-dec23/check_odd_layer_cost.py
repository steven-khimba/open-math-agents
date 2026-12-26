"""Exact tests on odd-origin forests and extra arithmetic layers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import divisors, factorint, totient, mobius, n_order

stats = Counter()

def layers(p,b,c):
    B=p**b
    pre={d:1 for d in divisors(c)}
    for q,r in factorint(B**c+1).items():
        d=1 if q==2 else int(n_order(B,q))//2
        pre[d]*=int(q**r)
    moved=1
    for d,H in pre.items():
        f=prod(F(B**s+1)**int(mobius(d//s)) for s in divisors(d))
        assert f.denominator==1
        gamma,delta=(H/f).as_integer_ratio()
        moved*=gamma
        N=b*int(totient(d))
        ratio=f/p**N
        assert F(2,3)<ratio<F(3,2) and abs(ratio-1)<=F(2,p)
        yield d,H,gamma,delta,N,ratio
    assert c%moved==0

def check(p,H,gamma,delta,N,ratio,V,par,X,h,edge):
    children={v:[w for w in V if par[w]==v] for v in V|{p}}
    j=sum(h[v] for v in V)
    def cost(S):
        I=prod(X[v]//edge[par[v],v] for v in S)
        M=H//prod(edge[p,v] for v in S if par[v]==p)
        for v in S:
            M*=(X[v]+1)//(p**h[v]*prod(edge[v,w] for w in children[v] if w in S))
        A=prod((F(X[v]+1,X[v]) for v in S),start=F(1))
        assert M*delta*p**j==A*ratio*gamma*I*p**N
        assert 2**len(S)<=M and A<2
        return I,M,A
    I,M,A=cost(V)
    keep=set()
    for v in V:
        if h[v]:
            while v!=p:
                keep.add(v)
                v=par[v]
    i,m,a=cost(keep)
    assert i<=I and m<=M
    assert p<=56*M*delta*gamma*I
    if gamma*I==1:
        assert j<N
    if j>=N:
        assert p**(j-N)<gamma*I
    if j==N:
        Q,B=m*delta,gamma*i
        assert Q%2==0 and B%2==1 and B<2*Q and Q<3*B
        assert sum((F(1,X[v]) for v in keep),F())*p<=3*(i+len(keep))
        assert p<=B*(6*(i+len(keep))+4)<=56*Q*B
        stats['balanced']+=1
    stats['excess']+=j>N
    stats['corrected']+=gamma*delta>1
    stats['shared']+=I>1
    stats['pruned']+=V!=keep
    stats['layers']+=1
    return I,M,j

for n in (6,60,90,87360,146361946186458562560000):
    X={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(y+1 for y in X.values())==2*n
    edge={(q,int(r)):int(r**e) for q,y in X.items() for r,e in factorint(y+1).items()}
    for p in set(X)-{2}:
        e=int(factorint(X[p])[p])
        todo=[{}]
        seen=set()
        while todo:
            par=todo.pop()
            key=frozenset(par.items())
            if key in seen:continue
            seen.add(key)
            V=set(par)
            for v,w in edge:
                if v in V|{p} and w not in V|{p,2}:
                    todo.append({**par,w:v})
            for hs in product(*(range(1+int(factorint(edge.get((v,p),1)).get(p,0))) for v in sorted(V))):
                h=dict(zip(sorted(V),hs))
                for c in divisors(e):
                    if c%2==0:continue
                    I=M=1
                    j=T=z=0
                    for d,H,gamma,delta,N,ratio in layers(p,e//c,c):
                        def in_layer(v):
                            while par[v]!=p:v=par[v]
                            return H%v==0
                        S={v for v in V if in_layer(v)}
                        i,m,r=check(p,H,gamma,delta,N,ratio,S,par,X,h,edge)
                        I*=i
                        M*=m
                        j+=r
                        T+=1
                        z+=i>1
                    assert p**T<=56**T*M*I*c**2
                    assert p**T<=p**(e-j+len(factorint(c))+z)*I*c
                    assert M<2*p**(e-j)*I
                    stats['forest partitions']+=1
print('five examples',dict(stats))
stats.clear()
# Extra local tests allow extra supplies to roots without requiring a perfect n.
for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
    for b in range(1,11):
        for c in range(1,38,2):
            if (p**(b*c)).bit_length()>70:continue
            for d,H,gamma,delta,N,ratio in layers(p,b,c):
                check(p,H,gamma,delta,N,ratio,set(),{},{},{},{})
                for q,k in factorint(H).items():
                    if q==2:continue
                    P=int(q**k)
                    for t in range(11):
                        x=P*q**t
                        j=0
                        y=x+1
                        while y%p==0:
                            j+=1
                            y//=p
                        if j>b*c:continue
                        check(p,H,gamma,delta,N,ratio,{q},{q:p},{q:x},{q:j},{(p,q):P})
print('extra local tests',dict(stats))
assert min(stats[k] for k in ['shared','balanced','corrected','pruned','excess'])>0
