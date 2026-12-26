"""Check changing-recipient counts with exact prime powers and integer weights."""
from collections import Counter
from itertools import product
from math import gcd,prod,log2
from random import Random
from pathlib import Path
import ast

data=ast.parse(Path(__file__).with_name('check_height.py').read_text())
known=ast.literal_eval(next(t.value for t in data.body if isinstance(t,ast.Assign) and t.targets[0].id=='known'))
stats=Counter()
for e in known:
    X={p:p**v for p,v in e.items()}
    edge={}
    for p,x in X.items():
        w=x+1
        for q in e:
            d=1
            while w%q==0:
                w//=q
                d*=q
            if d>1: edge[p,q]=d
        assert w==1
    order=sorted(set(e)-{2},key=X.get)
    for mask in range(1,1<<len(order)):
        rows=[v for j,v in enumerate(order) if mask>>j&1]
        m=len(rows)
        C=2*(4*m)**2
        B=[]; G=[]; J=[]; U=[]; cols=[]
        for i,v in enumerate(rows):
            S=set(rows[i:])
            cols.append(sorted([prod(y for (p,q),y in edge.items() if q==u and p not in S) for u in S],reverse=True))
            I=prod(cols[-1])
            B.append(I*C)
            U.append(prod(y for (p,q),y in edge.items() if p==v and q in S))
            J.append(prod(y for (p,q),y in edge.items() if p not in S and q==v))
            G.append(gcd(I,U[-1]))
        F=[]
        for i in range(m-1):
            fi,rem=divmod(B[i]**2,B[i+1])
            F.append(fi)
            if rem:
                from fractions import Fraction
                F[i]=Fraction(B[i]**2,B[i+1])
            assert F[i]>=J[i]
        for s in range(m-2):
            assert G[s]*C<=F[s]*F[s+1]
        for l in range(1,m-1):
            for i in range(l):
                r=l-i
                tail=prod(cols[l][r:])
                assert B[i]<=tail*C*prod(G[i:l])*prod(F[i:l])
                assert B[i]<=tail*F[i]**2*prod(F[i+1:l])**3*F[l]
                if r==1:
                    assert B[l+1]<=B[i]**3*tail
                else:
                    assert B[l]*B[l+1]<=B[i]**3*B[i+1]**4*prod(B[i+2:l])**3*tail
                stats['exact windows']+=1
                stats['nonempty tail']+=int(tail>1)
                stats['reuse']+=int(prod(G[i:l])>1)
                stats['removed']+=int(prod(J[i:l])>1)
print(dict(stats))
# Larger abstract transaction histories to exercise overlap and removal.
rng=Random(1052)
for trial in range(12000):
    r=rng.randint(1,12)
    w=rng.randint(1,2*r+4)
    rows=[[0]*(r+1) for _ in range(w)]
    overlap=[0]*r
    removed=[0]*r
    live=[]
    for col in rows:
        stop=rng.randrange(1,r+2)
        for t in range(stop):
            col[t]=rng.randrange(10001)
            if t: overlap[t-1]+=min(sum(col[:t]),col[t])
        if stop<=r: removed[stop-1]=sum(col)+removed[stop-1]
        else:
            live.append(sum(col))
            assert sum(col)-max(col)<=sum(min(sum(col[:t]),col[t]) for t in range(1,stop))
    amounts=sorted(live,reverse=True)
    assert sum(map(sum,rows))==sum(amounts)+sum(removed)
    assert min(map(sum,zip(*rows)))<=sum(overlap)+sum(removed)+sum(amounts[r:])
print('abstract histories',trial+1)
for r in range(1,9):
    lo,hi=1.5,2.
    for _ in range(60):
        x=(lo+hi)/2
        if (2-x)*(2+3*sum(x**j for j in range(1,r))+x**r)>1: lo=x
        else: hi=x
    lam=hi
    a=[3] if r==1 else [3,4]+[3]*(r-2)
    assert abs(lam**(r+1)+(r>1)*lam**r-sum(z*lam**j for j,z in enumerate(a)))<1e-10
    weights=[sum(a[k]*lam**k for k in range(j+1))/lam**(j+1) for j in range(r)]+[1.]
    assert max(weights)<=3 and abs(weights[-2]-lam-(r>1))<1e-10
    rho=log2(lam)
    print(r,round(lam,9),round(rho/(2*(1+rho)),9))
