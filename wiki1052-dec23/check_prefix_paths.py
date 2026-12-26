"""Finite local controls, independent of the two geometric inputs."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from random import Random
from sympy import factorint

stats=Counter()
for n in [6,60,90,87360,146361946186458562560000]:
    X={int(v):int(v)**int(e) for v,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    paid={q:[p for p,x in X.items() if not (x+1)%q] for q in X}
    for cutoff in range(1,1+max(x.bit_length() for x in X.values())):
        low={v for v,x in X.items() if v!=2 and x<=2**cutoff}
        c=2*prod((F(X[v],X[v]+1) for v in low),start=F(1))
        for q in factorint(c.denominator):
            assert q==2 or len(paid[q])>=2
        for high in range(cutoff,1+max(x.bit_length() for x in X.values())):
            middle={v for v,x in X.items() if v!=2 and 2**cutoff<x<=2**high}
            f=prod((F(X[v]+1,X[v]) for v in middle),start=F(1))
            t=prod(F(X[v]+1,X[v]) for v in X.keys()-low-middle)
            assert c/f==t and t>1
            if X[2]>=2**high:
                assert t-1<=F(2*len(X),2**high)
            stats['prefix comparisons']+=1

rng=Random(1052)
for _ in range(1000):
    x=rng.randint(1,2**60)
    for l in range(9):
        assert sum((F(x,2**j) for j in range(75) if 2**l*x<=2**j),F(0))<=F(2,2**l)
        stats['dyadic tail sums']+=1

# Power-series calculation by rate. D_v(t) = d_v t^w, all weights positive.
# The two rational recurrences for z_v and the abundance factor are tested
# independently against a coefficient calculation for the truncated product.
import sympy as sp
t=sp.symbols('t')
for _ in range(70):
    size=rng.randint(1,7)
    children=[[] for i in range(size)]
    for i in range(1,size):
        children[rng.randrange(i)].append(i)
    cap=26
    def times(a,b):
        out=Counter()
        for i,x in a.items():
            for j,y in b.items():
                if i+j<=cap:out[i+j]+=x*y
        return out
    def reciprocal(z):
        out=Counter({0:F(1)})
        for j in range(1,cap+1):
            out[j]=sum(c*out[j-i] for i,c in z.items() if i<=j)
        return +out
    xv,inv,weight={},{},{}
    for v in reversed(range(size)):
        d,w=rng.randint(2,8),rng.randint(1,3)
        # t tends to zero, so substitute t^(-w) in D_v.
        xv[v]=d*t**(-w)*prod(xv[c] for c in children[v])-1
        z=Counter({w:F(1,d)})
        for c in children[v]:z=times(z,inv[c])
        weight[v]=w+sum(weight[c] for c in children[v])
        assert min(z)==weight[v]
        inv[v]=+reciprocal(z)
        inv[v].pop(0)
        stats['tree vertices']+=1
    selected=[v for v in range(size) if rng.getrandbits(1)] or [0]
    f=Counter({0:F(1)})
    for v in selected:
        f=times(f,Counter({0:F(1)})+inv[v])
        for j in range(1,1+cap//weight[v]):
            assert f[j*weight[v]]>0
            stats['positive multiples']+=1
    num,den=sp.cancel(prod((xv[v]+1)/xv[v] for v in selected)).as_numer_denom()
    assert den.subs(t,0)!=0
    err=sp.Poly(den*sum(c*t**i for i,c in f.items())-num,t)
    assert all(err.nth(i)==0 for i in range(cap+1))
    stats['exact power series']+=1
print(dict(stats))

# Maximal depth classes in actual rooted forests, including long unary runs.
for trial in range(250):
    N=rng.randint(15,210)
    parent=[None]+[(i-1 if rng.random()<0.8 else rng.randrange(i)) for i in range(1,N)]
    depth=[0]
    for v in range(1,N): depth.append(depth[parent[v]]+1)
    for k in (1,2,4,8,13):
        paths={}
        for v in range(N):
            if depth[v]<k: continue
            path=[v]
            for _ in range(k):
                path.append(parent[path[-1]])
            paths[path[-1]]=set(path)
        if not paths: continue
        chosen=max(([p for v,p in paths.items() if depth[v]%(k+1)==j]
                    for j in range(k+1)),key=len)
        assert len(set.union(*chosen))==len(chosen)*(k+1)>=len(paths)
        stats['depth classes']+=1
print({'depth classes':stats['depth classes']})
