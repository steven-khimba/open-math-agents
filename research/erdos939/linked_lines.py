"""Simultaneous images along one-dimensional kernels on rank-two quotients."""
from link_primes import good,prod
from variable_cusp import generators,plus,rotations,allimages,project,mul,add,reduction
from itertools import product
from math import gcd
def dot(v,H,q,d):
    P=None
    for n,G in zip(v,H):P=add(P,mul(n,G,q,d),q,d)
    return P
def line(d,p,cards):
    D=generators(d)
    if D is None:return
    G,T=D
    if len(G)>2:return
    coeff=[]
    for g in G:
        R=plus(g,g,d)
        P=reduction(plus(R,R,d),p)
        if P==(0,0):return
        coeff.append(0 if P is None else P[0]*pow(P[1],-1,p)%p)
    if not any(coeff):return
    v=(0,) if len(G)==1 else (coeff[1],-coeff[0]%p)
    # Prove saturation by intersecting the kernels of maps to order-p groups.
    remaining={(1,)} if len(G)==1 else {(1,j) for j in range(p)}|{(0,1)}
    cert=[];projs={}
    for q,N in cards:
        if N%p or N%(p*p)==0:continue
        L=[mul(N//p,reduction(g,q),q,d) for g in G]
        if remaining:
            now={w for w in remaining if dot(w,L,q,d) is None}
            if len(now)<len(remaining):cert.append(q)
            remaining=now
        R=dot(v,L,q,d)
        if R is None:
            if len(G)==1:projs[q]=(N//p,{None:0})
            continue
        row={};S=None
        for j in range(p):
            row[S]=j
            S=add(S,R,q,d)
        assert S is None and len(row)==p
        projs[q]=(N//p,row)
    if remaining:return
    print('line',d,'rank',len(G),'coeff',coeff,'cert',cert,flush=True)
    return d,projs
def solve(t,p,limit=80000,indices=(0,1,2),zero=False):
    assert prod(t)%p==0 and p>2 and all(p%j for j in range(2,int(p**0.5)+1))
    primes=good(t,p,limit)
    data={}
    for i in indices:
        a,b,c=rotations(t)[i]
        Z=line(a*b*c*c,p,[(q,N[i]) for q,N in primes])
        if Z:data[i]=Z
    print('active',tuple(data))
    if not data:return False
    live=None
    for q,N in primes:
        if not all(q in projs for d,projs in data.values()):continue
        now=set()
        for xyz in allimages(t,q):
            vec=[]
            for i,(d,projs) in data.items():
                m,table=projs[q]
                P=project(rotations(t)[i],rotations(xyz)[i],q)
                V=mul(m,P,q,d)
                if V not in table:break
                vec.append(table[V])
            else:now.add(tuple(vec))
        live=now if live is None else live&now
        print(q,len(now),len(live),flush=True)
        if not live:return not zero
        if live=={tuple(0 for _ in data)}:
            print("only zero")
            if zero:return tuple(data)==tuple(indices)
    return False
if __name__=='__main__':
    for t,p in [((2,-431,-1),431),((1,-881,1),881),((8,-1,113),113)]:
        print('result',t,solve(t,p))
