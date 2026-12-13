"""Finite abundance bounds after deleting one large quotient prime."""
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from functools import lru_cache
from math import prod
from sympy import factorint, n_order, primerange
U=37
bases=(*primerange(3,U),U)
N=6
@lru_cache(None)
def primepower(x):
    if x==1:return None
    f=factorint(x)
    if len(f)!=1:return None
    p=next(iter(f))
    o=int(n_order(2,p))
    return p,(o&-o).bit_length()-2
@lru_cache(None)
def smallrow(p,e):
    return factorint(p**e+1)
def check(B):
    # U stands for any prime >= U, including multiple distinct choices
    exact=set(B)-{U}
    tail=prod(F(p,p-1) for p in B)
    byphase={}
    for v in product(*(range(N if p<U else 1) for p in B)):
        d=prod(p**i for p,i in zip(B,v))
        tail-=F(1,d)
        for x in (2*d-1,4*d-1):
            info=primepower(x)
            if info is None:continue
            p,h=info
            if p in exact or h<0:continue
            byphase.setdefault(h,[]).append((p,x,v))
    assert 0<=tail<1
    for E in product(range(1,6),repeat=len(B)):
        if max(E)<5:continue
        cap=[e if e<5 else None for e in E]
        for p,e in zip(B,E):
            if p==U or e==5:continue
            for z,m in smallrow(p,e).items():
                if z==2:continue
                if z in exact:
                    i=B.index(z)
                    if cap[i]!=None:cap[i]-=m
                elif U not in B or z<U:
                    # large deleted prime exceeds U**4+1
                    cap[0]=-1
        if any(c!=None and c<0 for c in cap):continue
        factor=prod(1+F(1,p**e) for p,e in zip(B,E))/(1-tail)
        for h,rows in [(-1,[]),*byphase.items()]:
            best={}
            for p,x,v in rows:
                if all(c==None or i<=c for i,c in zip(v,cap)):
                    best[p]=min(best.get(p,x),x)
            bound=factor*prod(1+F(1,x) for x in best.values())
            if bound>=F(19999,10000):
                assert B[:2]==(3,7) and E==(1,1,5) and h==1
                b=B[-1]
                # Enumerate feasible subsets using each of 3 and 7 at most once.
                # 37 and 61 together with 5,13 (separately) overshoot.
                vals=[(0,0,F(32,21))]
                for p,x,(i,j,l) in rows:
                    if i>1 or j>1: continue
                    vals += [(m+i,n+j,v*(1+F(1,x))) for m,n,v in vals
                             if m+i<=1 and n+j<=1 and v*(1+F(1,x))<2]
                bound=F(0)
                for m,n,v in vals:
                    # h=1 means all outside t=1. Tail requires positive b exponent.
                    start=b**(N if b<U else 1)
                    S=F(start,2*start-1)*F(b,b-1)/start*(1+F(1-m,3))*(1+F(1-n,7))
                    bound=max(bound,v*(1+F(1,b**5))/(1-S))
            yield bound,B,E,h
def groups():
    for B in combinations_with_replacement(bases,3):
        if len(set(B)-{U})==sum(x!=U for x in B):yield B

@lru_cache(None)
def alternate(x):
    if x==1:return None
    f=factorint(x)
    if len(f)!=1:return None
    p=next(iter(f))
    z=pow(2,(p-1)//((p-1)&(1-p)),p)
    if z==1:return p,-1
    i=0
    while z!=p-1:
        z=z*z%p
        i+=1
    return p,i

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for U,N,primepower in [(37,6,primepower),(41,5,alternate)]:
        bases=(*primerange(3,U),U)
        data=[row for B in groups() for row in check(B)]
        worst=max(data)
        assert worst[0]<F(999,500)
        print(U,N,len(data),worst[1:],float(worst[0]))
    assert F(999,500)*(1+F(1,2**128-1))**9*(1+F(1,2**1024))<2
