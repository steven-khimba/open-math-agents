"""Partial prime-power configurations. These are not new solutions."""
from fractions import Fraction as F
from math import comb,prod
from collections import Counter
from sympy import primerange,factorint

stats=Counter()
def odd(x):
    return x//(x&-x)

def check(root,power,partial):
    X={root:root**power}
    children={}
    C={}
    depth={root:0}
    def grow(p):
        children[p]=[]
        if len(X)>=8:return
        for q,k in factorint(X[p]+1).items():
            if q==2 or q in X or len(X)>=8:continue
            children[p].append(q)
            C[q]=q if partial and len(X)==1 else 1
            X[q]=q**k*C[q]
            depth[q]=depth[p]+1
            grow(q)
    grow(root)
    if max(depth.values())<2:return
    stats['trees']+=1
    stats['branching']+=any(len(v)>1 for v in children.values())
    stats['longest']=max(stats['longest'],max(depth.values())+1)
    stats['partial']+=partial
    for limit in (1,max(depth.values())):
        nodes=[p for p in X if depth[p]<=limit]
        for active in (set(nodes),{root}):
            base={}
            for p in nodes:
                J=prod(X[q]//C[q] for q in children[p])
                assert (X[p]+1)%(2*J)==0
                A=(X[p]+1)//J
                base[p]=F(prod(C[q] for q in children[p]),A*prod(X[q] for q in children[p] if q not in nodes))
                assert base[p]*prod(F(1,X[q]) for q in children[p] if q in nodes)==F(1,X[p]+1)
            cap=3
            M=cap*(limit+1)
            Q=prod(odd(b.denominator)**M for b in base.values())
            from functools import lru_cache
            @lru_cache(None)
            def expand(p,r):
                e=int(p in active)
                total=F()
                for v in range(cap+1 if r+e else 1):
                    coeff=comb(r+e+v-1,v) if v else 1
                    h=r+v
                    assert h<=M
                    total+=coeff*base[p]**h*prod(expand(q,h) for q in children[p] if q in nodes)
                    stats['local terms']+=1
                return total
            result=expand(root,0)
            target=prod(F(X[p]+1,X[p]) for p in active)
            assert 0<result<target and Q%odd(result.denominator)==0
            stats['expansions']+=1
for p in primerange(3,150):
    for k in range(1,6):
        for partial in (True,False):check(p,k,partial)

# Two-way payments including partial recipients.
powers={p**k:p for p in primerange(3,80) for k in range(1,7)}
for x,p in powers.items():
    for y,q in powers.items():
        if p==q or x>=y or (x+1)%q or (y+1)%p:continue
        def pay(a,b):
            r=1
            while a%b==0:
                a//=b
                r*=b
            return r
        u,v=pay(x+1,q),pay(y+1,p)
        if y%u or x%v:continue
        C=(y//u)*(x//v)
        abundance=F((x+1)*(y+1),x*y)
        assert abundance==F(((x+1)//u)*((y+1)//v),C)
        assert F(1,C)<=abundance-1<=F(4,x)
        assert y<=x*(y//u)
        stats['cycles']+=1
assert min(stats.values())>0
print(dict(stats))
