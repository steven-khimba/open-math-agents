"""Finite controls for BalancedLayers. No numerical experiment proves its asymptotic claims."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod
from random import Random
from sympy import factorint

c=Counter()
def subsets(x):
    for k in range(len(x)+1):
        for s in combinations(x,k):
            yield set(s)
def vp(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k
def val(y,p):
    return vp(y.numerator,p)-vp(y.denominator,p)

def audit(p,e,X,edge,par,order):
    b=e//prod(order)
    chain=[b]
    for l in order:chain.append(chain[-1]*l)
    first={q:next(i for i,k in enumerate(chain) if (p**k+1)%q==0)
           for v,q in edge if v==p}
    moved=Q(1)
    groups=[]
    for i,k in enumerate(chain):
        Y=prod(edge[p,q] for q in first if first[q]==i)
        prev=chain[i-1] if i else 0
        F=(p**k+1)//(p**prev+1 if i else 1)
        cor=Q(Y,F)
        moved*=cor.numerator*cor.denominator
        if not i:continue
        assert (F>order[i-1] and Y>1) or (p,k,F,Y)==(2,3,3,1)
        V=[q for q in first if first[q]==i and par.get(q)==p]
        for v in V:
            V.extend(q for q in par if par[q]==v)
        assert len(set(V))==len(V)
        A=prod((Q(X[v]+1,X[v]) for v in V),start=Q(1))
        I=prod(X[v]//edge[par[v],v] for v in V)
        out=Y*prod(X[v]+1 for v in V)//prod(edge[par[v],v] for v in V)
        assert Q(out,I)==A*Y
        c['quotient layers']+=1
        c['shifted layers']+=cor!=1
        groups.append((V,F,k-prev,Y))
    assert b*b*moved<=e*e
    assert len({v for V,*_ in groups for v in V})==sum(len(V) for V,*_ in groups)
    for cutoff in {1,*[X[v]+1 for V,*_ in groups for v in V]}:
        ratios=[Q(F,p**d)*prod(Q(X[v]+1,X[v]) for v in V if X[v]>=cutoff)
                for V,F,d,Y in groups]
        for i,(V,F,d,Y) in enumerate(groups):
            c['cut ratios']+=1
            if p!=2:assert ratios[i]!=1
            for v in V:
                if X[v]>=cutoff or (par[v]!=p and X[par[v]]<cutoff):continue
                P=edge[par[v],v]
                miss=vp(X[v]//P,v)
                residual=[]
                for j,(_,f,_,y) in enumerate(groups):
                    a=val(ratios[j],v)-val(Q(f,y),v)-(vp(P,v) if j==i else 0)
                    assert a>=0
                    residual.append(a)
                assert sum(residual)<=miss
                c['private coordinates']+=1
                c['partial inputs']+=miss>0
                c['interior crossings']+=par[v]!=p

for n in (6,60,90,87360,146361946186458562560000):
    ex={int(p):int(e) for p,e in factorint(n).items()}
    X={p:p**e for p,e in ex.items()}
    edge={(v,int(q)):int(q**e) for v,x in X.items() for q,e in factorint(x+1).items()}
    assert prod(x+1 for x in X.values())==2*n
    odd=set(X)-{2}
    for G in subsets(odd):
        if not G:continue
        I=prod(y for (v,q),y in edge.items() if q in G and v not in G)
        O=prod(y for (v,q),y in edge.items() if q not in G and v in G)
        assert 2**len(G)<=O and I<O<2*I
        assert Q(O,I)==prod(Q(X[v]+1,X[v]) for v in G)
        c['odd cuts']+=1
    split={q for q in odd if sum(w==q for v,w in edge)>1}
    for p,e in ex.items():
        order=[q for q,k in factorint(e).items() if q!=2 for _ in range(k)]
        if not order:continue
        for stops in subsets(split-{p}):
            par={q:max((v for v in X if (v,q) in edge),key=lambda v:edge[v,q])
                 for q in odd-{p}-stops}
            for perm in set(permutations(order)):audit(p,e,X,edge,par,perm)
print('Known examples',dict(c))
c.clear()
# Artificial forests of stars with one outside copy on each chosen root.
# Only the incident payment equations at the tested destinations are imposed.
for p in (2,3,5,7,11,13,17,19):
    for e in range(3,121):
        if (p**e).bit_length()>105:continue
        order=[q for q,k in factorint(e).items() if q!=2 for _ in range(k)]
        if not order:continue
        edge={(p,int(q)):int(q**k) for q,k in factorint(p**e+1).items()}
        par={q:p for v,q in edge if q!=2}
        X={q:q*edge[p,q] for q in par}
        # A modelling row can pay another root accidentally. Keep an independent set.
        touched={q for q in par if any((x+1)%q==0 for x in X.values())}
        par={q:p for q in par if q not in touched}
        X={q:X[q] for q in par}
        for perm in set(permutations(order)):
            audit(p,e,X,edge,par,perm)
assert min(c[x] for x in ('shifted layers','partial inputs','private coordinates'))>0
print('Synthetic stars',dict(c))
# Simulate log sizes as integer weights. No assumption of equal-sized factors.
rng=Random(1052)
for r in (1,2,4,8):
    for mode in range(3):
        data=[rng.randrange(1,100) if mode else 2 for _ in range(20000*r)]
        if mode==2:data.extend(2**j for j in range(10,31))
        data.sort()
        L=sum(data)
        while 1000*r*data[-1]>L:
            L-=data.pop()
            c['trimmed']+=1
        cols=[sum(data[::-1][j::32*r]) for j in range(32*r)]
        assert sum(cols)==L and max(cols)-min(cols)<=max(data)
        assert 40*r*min(cols)>=L and 24*r*max(cols)<=L
        c['balanced lists']+=len(cols)
print('Weight controls',{k:c[k] for k in ('trimmed','balanced lists')})
# Check the logarithmic volume inequalities with integer upper bounds.
# θ=1/t, W=L/(8r). Use ceilings for losses, floors for gains.
checks=0
for t in (9,16,32,100,1000):
    for r in (1,2,7,128,100000):
        for factor in (1,2,100,100000):
            h=factor*t*100000*r*r
            for L in (h//(2*t),h,h*h):
                K=(h+140*t*r-1)//(140*t*r)
                u=(1000*t*r*L+h-1)//h
                assert K*u>r*((L+8*r-1)//(8*r)+u+h.bit_length()+12)
                assert 8*r*(L//4)>r*(L+L//4+h.bit_length()+12)
                assert u<=L//(100*r)+1
                checks+=1
print('Volume bounds checked',checks)
