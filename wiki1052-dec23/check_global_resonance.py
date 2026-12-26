"""Exact controls for the forest identity."""
from fractions import Fraction as Q
from math import gcd, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")


def mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B):
            C[i+j]+=x*y
    return C


count=0
for n in (6,60,90,87360,146361946186458562560000):
    X={p:p**e for p,e in factorint(n).items()}
    a=X[2].bit_length()-1
    nodes=set(X)-{2}
    m=len(nodes)
    edges={(p,q):gcd(X[p]+1,X[q]) for p in X for q in nodes}
    t={p:((X[p]+1)&-(X[p]+1)).bit_length()-1 for p in nodes}
    assert sum(t.values())==a+1
    order=[2]
    parent={}
    for p in order:
        for q in sorted(nodes):
            if q not in parent and edges[p,q]>1:
                parent[q]=p
                order.append(q)
    assert len(parent)==m
    I={q:X[q]//edges[parent[q],q] for q in nodes}
    O={p:((X[p]+1)>>t[p])//prod(edges[p,q] for q in nodes if parent[q]==p)
       for p in nodes}
    W=prod(I.values())
    assert W==prod(O.values()) and W*2**(3*a)<=n*2**(3*m)
    for d in (Q(i,j) for i in range(1,2*a+2) for j in range(1,6)):
        b={p:int(t[p]/d+Q(1,2)) for p in nodes}
        if not any(b.values()):
            b[max(t,key=t.get)]=1
        F={}
        for p in reversed(order):
            z=[W] if p==2 else [0]*b[p]+[O[p]<<t[p]]
            for q in nodes:
                if parent[q]==p:
                    z=mul(z,[Q(v,I[q]) for v in F[q]])
            if p!=2:
                z[0]-=1
                assert sum(z)==X[p]
            F[p]=z
        P=F[2]
        P[0]-=W
        P[-1]-=W<<a
        assert all(int(x)==x for x in P) and sum(P)==0 and any(P)
        j=next(i for i,v in enumerate(P) if v)
        err=[t[p]-d*b[p] for p in nodes]
        lo=d*(j+1)+sum(min(0,e) for e in err)-1
        hi=d*j+sum(max(0,e) for e in err)
        y=abs(int(P[j]))
        assert (y&-y).bit_length()-1>=lo
        assert y<=((1<<m)+2)*W**2*(1<<int(hi))
        count+=1
print("five examples, exact polynomial checks",count)
