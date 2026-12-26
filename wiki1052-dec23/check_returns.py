"""Exact partial successor forests over small odd prime powers."""
from sympy import factorint, primerange
from math import prod
from fractions import Fraction as F
from collections import Counter
stats=Counter()
def check(p,e):
    # Grow a tree of actual simple prime factors. Never reuse a prime.
    X={0:p**e}
    parent={}
    marks={}
    def explore(v):
        f=factorint(X[v]+1)
        if p in f: marks[v]=f[p]
        for q,k in f.items():
            if k==1 and q not in (2,p) and q not in X:
                parent[q]=v
                X[q]=q
                explore(q)
    explore(0)
    if len(marks)<3: return
    for reverse in [False,True]:
        for partial in [False,True]:
            h={v:(1 if partial else u) for v,u in marks.items()}
            if sum(h.values())>=e: continue
            order=sorted(h,key=lambda v:(h[v],-v if reverse else v))
            cuts=[]
            for i,v in enumerate(order):
                active=set(order[i:])
                rows=set()
                for w in active:
                    while w:
                        rows.add(w)
                        w=parent[w]
                a={}
                for w in rows|{0}:
                    pay=p**(h[w] if w in active else 0)*prod(q for q in rows if parent[q]==w)
                    a[w],rem=divmod(X[w]+1,pay)
                    assert not rem and a[w]%2==0
                L=prod(a.values())
                b=e-sum(h[w] for w in active)
                D=L-p**b
                cuts.append((rows,a,b,D))
            if cuts[0][3]>=p**cuts[0][2]: continue
            K=2*(len(cuts[0][0])+1)
            stats['forests']+=1
            stats['tied']+=int(len(set(h.values()))<len(order))
            stats['partial']+=int(h!=marks)
            for i,v in enumerate(order):
                rows,a,b,D=cuts[i]
                G=K*F(p**b,p**h[v])
                assert 1<=D<=G
                if i==len(order)-1: continue
                other,aa,bb,DD=cuts[i+1]
                assert bb==b+h[v]
                GG=K*F(p**bb,p**h[order[i+1]])
                if i:
                    z=h[order[i-1]]
                    assert p**z<=8*G*max(G,GG)
                    assert p**(bb+h[order[i+1]])<=8*K**3*p**(3*b+cuts[i-1][2])
                    stats['three-site inequalities']+=1
                if v in other:
                    assert DD%p**h[v]==0
                    stats['surviving ancestor']+=1
                    continue
                w=v
                A=1
                R=F(0)
                path=[]
                theta=F(D*p**h[v],p**b)
                while w and w not in other:
                    assert (theta-R)*G*A>=1
                    path.append(w)
                    A*=a[w]
                    R+=F(1,A)
                    w=parent[w]
                assert set(path)==rows-other
                assert theta-R==F(DD+D*R,p**b)>0
                assert (theta-R)*G*A>=1
                assert max([a[q] for q in path]+[prod(a.values())//A])<=8*G*max(G,GG)
                stats['paths']+=1
                stats['multiple steps']+=int(len(path)>1)
                stats['folded at parent']+=int(bool(w))
                stats['folded at origin']+=int(not w)
for p in primerange(3,25):
    for e in range(4,100):
        if (p**e).bit_length()<=102: check(p,e)
print(dict(stats))
assert all(stats[k] for k in ('forests','tied','partial','three-site inequalities','surviving ancestor','multiple steps','folded at parent','folded at origin'))
