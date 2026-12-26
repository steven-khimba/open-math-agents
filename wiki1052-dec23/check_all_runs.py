"""Finite controls for AllRuns.md with ordinary Python 3."""
from itertools import product
from fractions import Fraction as F
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

def v2(n):
    return (n & -n).bit_length()-1

# Test the square argument, including tiny powers where the cutoff matters.
tests=0
for h in range(3,121):
    L=(4*h**3).bit_length()+1
    for p in range(3,h+1,2):
        for e in range(1,151):
            j=v2(p**e-1)
            if j>L:
                assert e%2==0 and e>2*h
            tests+=1
for d in range(2,70):
    for u in range(d,d+100):
        v2candidate=1+d*d*(u*u-1)
        assert isqrt(v2candidate)==d*u-1
print("lifting controls",tests,"square gaps",68*100)

pairs=list(product((2,4,6,10),(1,3,5)))
cases=fix=nontrivial=0
for k in range(1,6):
    for path in product(pairs, repeat=k):
        A,B,D=1,0,1
        for c,j in reversed(path):
            A,B,D=c*A,c*B+D,j*D
            assert B+D<=A*D
        assert abs(A-B-D)<A*D
        cases+=1
        if A-B!=D:
            continue
        fix+=1
        x=F(1)
        U=1
        for c,j in path:
            assert 0<x<=U
            U*=j
            x=(j*x+1)/c
        assert x==1 and U==D
        marks=[i for i,(_,j) in enumerate(path) if j>1]
        if not marks:
            assert A==2**k
            continue
        nontrivial+=1
        d=X=1
        for c,j in reversed(path[max(marks):]):
            X=c*X-1
            d=c*d
        assert 1<=X<=D and X%2
        for h in (1,9,47):
            y=(1<<h)*6+1
            for c,j in reversed(path[max(marks):]):
                y=c*y-1
            assert y-X==6*d*(1<<h)
print("affine paths",cases,"fixed",fix,"nontrivial",nontrivial)

# Check disjoint pieces, L >= B and persistence, with self-loops allowed.
cases=loops=0
for n in range(1,6):
    for par in product(range(-1,n),repeat=n):
        heights=[(2*i+par[i])%4+1 for i in range(n)]
        def pieces(T):
            cut={i for i in range(n) if heights[i]>=T}
            ends={i:set() for i in cut}
            inside={i:set() for i in cut}
            for i in range(n):
                u=par[i]
                for _ in range(n):
                    if u==-1: break
                    if u in cut:
                        (ends if i in cut else inside)[u].add(i)
                        break
                    u=par[u]
            assert sum(len(v) for v in ends.values())<=len(cut)
            assert sum(len(v)>1 for v in ends.values())<=sum(not v for v in ends.values())
            assert sum(len(v) for v in inside.values())<=n-len(cut)
            return ends,inside
        layers=[pieces(t) for t in range(1,5)]
        for t,(ends,inside) in enumerate(layers):
            for i,v in ends.items():
                if len(v)!=1: continue
                j=next(iter(v))
                loops+=i==j
                for E,I in layers[t:min(heights[i],heights[j])]:
                    assert E[i]=={j} and I[i]==inside[i]
            cases+=1
print("directed cuts",cases,"unary loops",loops)

# All choices at every subset of each example. Cross-check the root grouping
# and the irregular count without an asymptotic threshold or guessed constant.
def factor(n):
    p=2
    while n>1:
        if p*p>n:
            yield n,n
            return
        x=1
        while n%p==0:
            x*=p
            n//=p
        if x>1:
            yield p,x
        p+=1

subsets=choices=cyclic=0
for n in (6,60,90,87360,146361946186458562560000):
    X=dict(factor(n))
    assert prod(X.values())==n and prod(x+1 for x in X.values())==2*n
    O=sorted(set(X)-{2})
    pay={v:dict(factor(x+1)) for v,x in X.items()}
    for mask in range(1<<len(O)):
        H=[p for i,p in enumerate(O) if (mask>>i)&1]
        subsets+=1
        I={v:prod(pay[q].get(v,1) for q in set(X)-set(H)) for v in H}
        ps={v:([(0,I[v])] if I[v]>1 else [])+
            [(q,pay[q][v]) for q in H if v in pay[q]] for v in H}
        assert all(prod(b for q,b in ps[v])==X[v] for v in H)
        for pick in product(*(ps[v] for v in H)):
            choices+=1
            par={v:q for v,(q,b) in zip(H,pick)}
            M={v:b for v,(q,b) in zip(H,pick)}
            J={v:X[v]//M[v] for v in H}
            kids={v:[u for u in H if par[u]==v] for v in H}
            t={v:v2(X[v]+1) for v in H}
            U={v:prod(b for w,b in pay[v].items() if w!=2 and par.get(w)!=v)
               for v in H}
            assert all((U[v]<<t[v])*prod(M[w] for w in kids[v])==X[v]+1 for v in H)
            reg={v for v in H if t[v]==J[v]==U[v]==len(kids[v])==1}
            ends=[v for v in reg if kids[v][0] not in reg]
            assert len(ends)<=len(H)-len(reg)
            visited=set()
            for v in ends:
                while v in reg:
                    assert v not in visited
                    visited.add(v)
                    v=par[v]
            assert reg==visited
            trees=set()
            for v in H:
                if par[v]:
                    assert J[v]%I[v]==0
                    continue
                stack=[v]
                limit=1
                while stack:
                    u=stack.pop()
                    assert u not in trees
                    trees.add(u)
                    limit*=U[u]*J[u]<<t[u]
                    stack.extend(kids[u])
                assert I[v]<=limit
            cyclic+=len(trees)<len(H)
            retained={v for v in H if t[v]<=4 and U[v]==1 and len(kids[v])==1
                      and J[kids[v][0]]==1}
            bottoms=len(H)-len(retained)
            bad=sum(U[v]>1 for v in H)+sum(J[v]>1 for v in H)+sum(t[v]>=5 for v in H)
            assert bottoms<=2*(bad+2)
            assert sum(t[v]-1 for v in retained)<=17*(bottoms+6)+18
print("example subsets",subsets,"selections",choices,"with cycles",cyclic)
