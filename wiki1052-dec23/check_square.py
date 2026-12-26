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
            err=(d-k*f)*x+k*(t*g-f)
            assert k*f*y==d*x*x+err
            assert d*k*B[i+1]<=B[i]**2
            assert abs(err)<=d*x+k*f*x+k*t*g+k*f
            if not err: assert k*f%x==0
            stats['positive' if err>0 else 'negative' if err<0 else 'zero']+=1
print('consecutive identities',dict(stats))
rng=Random(1052)
# Synthetic walks with drops, flat segments and final crossings.
# Coordinates are log b in sixteenths. Every good window is assigned
# an introduction at one of its first three indices.
for trial in range(500):
    n=rng.randrange(20,130)
    z=[0]
    for j in range(n):
        z.append(z[-1]+rng.choice([16,16,16,16,16,15,12,8,0,-12]))
    windows=[]
    for x in range(z[-1]-64):
        i=max(j for j,w in enumerate(z) if w<=x)
        assert i+4<=n and x-16<z[i]<=x
        if sum(16+z[j]-z[j+1] for j in range(i,i+4))>=3:
            windows.append((x,i,None))
        else:
            windows.append((x,i,rng.randrange(i,i+3)))
    for y in range(0,z[-1],11):
        jmax=max(j for j,w in enumerate(z) if w<=y)
        cost=sum(16+z[j]-z[j+1] for j in range(jmax))
        low=sum(1 for x,i,k in windows if x+64<=y and k is None)
        assert 4*16*cost>=3*low
        high=[k for x,i,k in windows if x>=y and k is not None]
        assert len(high)<=3*16*len(set(high))
        stats['scales']+=1
print('synthetic scales',stats['scales'])
# Enclose ln 2 and ln(4/3) with the positive atanh series.
def bounds(x):
    z=(x-1)/(x+1)
    lo=sum(2*z**(2*i+1)/(2*i+1) for i in range(18))
    return lo,lo+2*z**37/(37*(1-z*z))
lo,hi=bounds(F(2))
s,t=bounds(F(4,3))
alpha=1/(40*hi)
beta=s/(3*hi)
k=alpha*beta/(2*(alpha+beta))
assert 1/(4*(1+k)) < F(246475,1000000)
print('coefficient upper bound',float(1/(4*(1+k))))
