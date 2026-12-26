"""Exact check of the elimination identity and discrete window charges."""
import ast
from collections import Counter
from fractions import Fraction as F
from math import prod, log, log2
from pathlib import Path
from random import Random

tree=ast.parse(Path(__file__).with_name('check_height.py').read_text())
known=ast.literal_eval(next(t.value for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='known'))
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
        B=[]; D=[]; K=[]
        for i,v in enumerate(rows):
            S=set(rows[i:])
            I=prod(y for (p,q),y in edge.items() if p not in S and q in S)
            L=prod(y for (p,q),y in edge.items() if p in S and q not in S)
            J=prod(y for (p,q),y in edge.items() if p not in S and q==v)
            A=prod(y for (p,q),y in edge.items() if p==v and q not in S)
            K.append(A*J)
            B.append(C*I)
            D.append(L-I)
            assert 0<D[-1]<I
        for i in range(m-2):
            x,y=X[rows[i]],X[rows[i+1]]
            d,f,g=D[i:i+3]
            k,t=K[i:i+2]
            assert d*k*B[i+1]<=B[i]**2
            for shift in (0,1):
                err=(d-k*f)*x+k*(t*g-(1-shift)*f)
                assert k*f*(y+shift)==d*x*x+err
                assert abs(err)<=d*x+k*f*x+k*t*g+k*f
                assert err%2==1
                stats[shift,'positive' if err>0 else 'negative']+=1
print('consecutive identities',dict(stats))
rng=Random(1052)
# Synthetic last crossings on a 1/16 grid. Assign each window either
# its three weighted losses or an introduction in the first two steps.
for trial in range(500):
    n=rng.randrange(20,130)
    z=[0]
    for j in range(n):
        z.append(z[-1]+rng.choice([16,16,16,16,16,15,12,8,0,-12]))
    windows=[]
    for x in range(z[-1]-48):
        i=max(j for j,w in enumerate(z) if w<=x)
        assert i+3<=n and x-16<z[i]<=x
        windows.append((x,i,None if rng.randrange(2) else rng.randrange(i,i+2)))
    for y in range(0,z[-1],11):
        jmax=max(j for j,w in enumerate(z) if w<=y)
        cost=Counter()
        high=Counter()
        for x,i,k in windows:
            if k is None and x+48<=y:
                for j,u in enumerate((3,6,4)):
                    cost[i+j]+=u
            if k is not None and x>=y: high[k]+=1
        assert max(cost,default=-1)<jmax
        assert max(cost.values(),default=0)<=13*16
        assert max(high.values(),default=0)<=2*16
        stats['scales']+=1
print('synthetic scales',stats['scales'])
# Enclose ln 2 and ln(4/3) with the positive atanh series.
def bounds(x):
    z=(x-1)/(x+1)
    lo=sum(2*z**(2*i+1)/(2*i+1) for i in range(18))
    return lo,lo+2*z**37/(37*(1-z*z))
lo,hi=bounds(F(2))
s,t=bounds(F(4,3))
alpha=1/(26*hi)
beta=s/(2*hi)
k=alpha*beta/(2*(alpha+beta))
assert 1/(4*(1+k)) < F(244645,1000000)
print('coefficient upper bound',float(1/(4*(1+k))))
assert 1/(1+2*k)<F(958055,1000000)
print('peak upper bound',float(1/(1+2*k)))
