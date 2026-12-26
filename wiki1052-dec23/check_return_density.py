"""Partial prime-power forests for ReturnDensity. Not global solutions."""
from sympy import factorint,primerange
from math import comb,prod
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache

stats=Counter()
def check(p,e):
    X={0:p**e}
    parent={}
    h={}
    def explore(v):
        f=factorint(X[v]+1)
        if p in f:h[v]=f[p]
        for q,k in f.items():
            if k==1 and q not in (2,p) and q not in X:
                parent[q]=v
                X[q]=q
                explore(q)
    explore(0)
    if not h or sum(h.values())>=e:return
    rows={0}
    for v in h:
        while v:
            rows.add(v)
            v=parent[v]
    kids={v:[w for w in rows if w and parent[w]==v] for v in rows}
    a={}
    for v in rows:
        a[v],rem=divmod(X[v]+1,p**h.get(v,0)*prod(kids[v]))
        assert not rem and a[v]%2==0
    b=e-sum(h.values())
    if prod(a.values())>=2*p**b:return
    stats['forests']+=1
    A,c,x,child,powr={},{},{},{},{}
    def group(v):
        w=v
        path=[w]
        while w not in h and len(kids[w])==1:
            w=kids[w][0]
            path.append(w)
        stats['longest group']=max(stats['longest group'],len(path))
        A[v]=a[w]
        c[v]=1
        for t in reversed(path[:-1]):
            A[v]*=a[t]
            c[v]=a[t]*c[v]+1
        x[v]=X[v]
        child[v]=kids[w]
        powr[v]=h.get(w,0)
        assert 1<=c[v]<A[v]
        assert x[v]+c[v]==A[v]*p**powr[v]*prod(child[v])
        assert F(x[v]+c[v],x[v])==prod(F(X[t]+1,X[t]) for t in path)
        for t in child[v]:group(t)
    for r in kids[0]:group(r)
    assert len(x)<2*len(h)
    assert prod(A.values())*a[0]==prod(a.values())
    y={v:F(c[v],x[v]+c[v]) for v in x}
    assert max(y.values())<F(1,3)
    assert p**b*(1+F(1,p**e))*prod(1/(1-Y) for Y in y.values())==prod(a.values())
    for v in x:
        assert y[v]==F(c[v],A[v]*p**powr[v])*prod(y[w]/(c[w]*(1-y[w])) for w in child[v])
    stats['groups']+=len(x)
    stats['nonunit offsets']+=sum(k>1 for k in c.values())
    stats['forks']+=sum(len(kids)>1 for kids in child.values())
    for cut in (None,1,2):
        kept=set()
        def visit(v,depth):
            kept.add(v)
            if cut is None or depth<cut:
                for w in child[v]:visit(w,depth+1)
        for v in kids[0]:visit(v,1)
        boundary={w for v in kept for w in child[v] if w not in kept}
        for active in (kept,set(kids[0])):
            @lru_cache(None)
            def expand(v,r):
                i=int(v in active)
                base=F(c[v],A[v]*p**powr[v]*prod(x[w] if w in boundary else c[w] for w in child[v]))
                ans=F()
                for j in range(4 if r+i else 1):
                    coeff=comb(r+i+j-1,j) if j else 1
                    ans+=coeff*base**(r+j)*prod(expand(w,r+j) for w in child[v] if w in kept)
                return ans
            approx=prod(expand(v,0) for v in kids[0])
            assert 0<approx<prod(1/(1-y[v]) for v in active)
            M=3*len(kept)
            Q=(prod(A[v]*c[v] for v in kept)*prod(x[w] for w in boundary))**M
            den=(approx*Q).denominator
            while den%p==0:den//=p
            assert den==1
            stats['expansions']+=1
            stats['with boundary']+=bool(boundary)
for p in primerange(3,25):
    for e in range(4,100):
        if (p**e).bit_length()<=102:check(p,e)
print(dict(stats))
assert all(stats[k]>0 for k in ('forks','nonunit offsets','with boundary'))
