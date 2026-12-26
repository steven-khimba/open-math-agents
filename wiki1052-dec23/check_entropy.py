"""Finite numerical controls. Heights and graph cuts use bits, entropy uses nats."""
from collections import Counter
from math import log, log2, prod
import ast, pathlib, random
known=next(ast.literal_eval(s.value) for s in ast.parse(pathlib.Path(__file__).with_name('check_height.py').read_text()).body if isinstance(s,ast.Assign) and s.targets[0].id=='known')
stats=Counter()
C=2*log(2)
def potential(t,F):
    x=1+(F/t)%1
    return t*(C*(x-1)-x*log(x))
def ent(x,H):
    return x*log(H/x) if x else 0
def check(H,src,edges,c):
    B=sum(src)+c
    A=max(H)
    energy=sum(ent(x,H[j]) for j,x in enumerate(src))+sum(ent(x,H[j]) for (i,j),x in edges.items())
    F=B
    last=B
    budget=0
    bonus=0
    for i,h in enumerate(H):
        J=src[i]+sum(x for (p,q),x in edges.items() if q==i and p<i)
        u=sum(x for (p,q),x in edges.items() if p==i and q>i)
        assert abs(src[i]+sum(x for (p,q),x in edges.items() if q==i)-h)<1e-7
        assert sum(x for (p,q),x in edges.items() if p==i)<=h+1e-7
        assert F>=h-1e-7
        if h>last:
            assert F*log(h/last)+1e-7>=C*(h-last)+potential(h,F)-potential(last,F)
            for k in range(2,int(F/last)+1):
                bonus+=log(2)*max(0,min(h,F/k)-last)
            budget+=F*log(h/last)
            last=h
        if B<h<A:
            cost=ent(u,h)+ent(max(0,h-J),h)
            assert cost+1e-7>=abs(potential(h,F+u-J)-potential(h,F))
            bonus+=.4*cost
            budget+=cost
        F+=u-J
    assert abs(F-c)<1e-7
    if A>B:
        assert energy+c*log(A/B)+1e-6>=budget>=C*(A-B)-.39*B-1e-6
        assert energy+c*log(A/B)+1e-6>=C*(A-B)-.4*c+bonus
        stats['nontrivial']+=1
    return energy
for e in known:
    X={p:p**k for p,k in e.items()}
    rows=sorted(set(e)-{2},key=X.get)
    def weight(p,q):
        x=X[p]+1
        v=0
        while x%q==0: v+=1;x//=q
        return v*log2(q)
    check([log2(X[p]) for p in rows],[weight(2,q) for q in rows],{(i,j):weight(p,q) for i,p in enumerate(rows) for j,q in enumerate(rows)},log2(2*len(rows)))
    stats['known']+=1
rng=random.Random(1052)
for k in range(2,20):
    n=2**k
    H=[2**i for i in range(k+1)]
    edges={(i,k):h for i,h in enumerate(H[:-1])}
    edges.update({(k,i):h for i,h in enumerate(H[:-1])})
    energy=check(H,[0]*k+[1],edges,0)
    assert abs(energy-C*(n-1))<1e-6
    stats['sharp']+=1
    for _ in range(100):
        new=edges.copy()
        seed=1
        for i in range(k-1):
            # Divert some flow from peak -> i -> peak and peak -> i+1 -> peak
            # through a two-way cycle without changing any row height.
            r=rng.randint(0,min(new[i,k],new[i+1,k]))
            for j in (i,i+1):
                new[j,k]-=r;new[k,j]-=r
            new[i,i+1]=new[i+1,i]=r
            seed+=2*r
        # The added cycles leave every prefix cut at least the next height
        # only with some external slack. Use the actual largest shortfall.
        c=max(H[i]-seed-sum(x for (p,q),x in new.items() if p<i<=q) for i in range(k+1))
        check(H,[0]*k+[seed],new,max(0,c))
        stats['cycles']+=1
print(dict(stats))
