"""Affine congruences from u+w, u-w and u+iw for w=2^t v."""
from square_partition import bit,rank,odd,gcd,Counter,recover
from functools import lru_cache
from math import isqrt,prod
from itertools import product,combinations
@lru_cache(None)
def prime_data(p):
    for b in range(2,isqrt(p)+1,2):
        a=isqrt(p-b*b)
        if a*a+b*b==p:
            j=a*pow(b,-1,p)%p
            assert j*j%p==p-1
            return a,b,j
    raise ValueError(p)
def equations(A,B,C,t,x):
    def char(p,Q):return sum(bit(q,p) for q in Q if p!=q)%2
    U={q for q in C if x[q]}
    F={q for q in B if x[q]}
    out=[]
    for p in sorted(A|B|C):
        j=prime_data(p)[2]
        if p in A and x[p]:j=p-j
        G=0
        for q in A:
            a,b,_=prime_data(q)
            G^=bit(a+(-b if x[q] else b)*j,p)
        d=bit(2,p)
        if p in A:
            out.extend([char(p,F)^char(p,U)^bit(1-j,p), G^d^char(p,U)])
        elif p in B:
            out.extend([char(p,B-F if x[p] else F)^d^char(p,U),
                        G^char(p,U)^bit(1+(-j if x[p] else j),p)])
        else:
            out.extend([char(p,F)^char(p,C-U if x[p] else U)^(t*d*x[p]%2),
                        G^char(p,F)^(d*x[p])])
    out.append((sum(bit(2,q) for q in F|U)+int(t==2))%2)
    return out
def affine(A,B,C,t):
    H=sorted(A|B|C)
    x=dict.fromkeys(H,0)
    const=equations(A,B,C,t,x)
    columns=[]
    for p in H:
        x[p]=1
        columns.append([u^v for u,v in zip(const,equations(A,B,C,t,x))])
        x[p]=0
    return list(zip(*columns,const))
def possible(A,B,C,t):
    rows=affine(A,B,C,t)
    return rank(rows)==rank([r[:-1] for r in rows])
def check(u,v,t):
    w=v<<t
    if u<w:return
    A,B,C=[set(odd(z)) for z in (u*u+w*w,u*u-w*w,u*v)]
    H=sorted(A|B|C)
    if any(p%4!=1 for p in H):return
    x={p:int((prime_data(p)[2]*w-u)%p!=0) if p in A else int((u+w)%p==0) if p in B else int(u%p==0) for p in H}
    assert not any(equations(A,B,C,t,x)),(u,v,t,A,B,C,x,equations(A,B,C,t,x))
    assert possible(A,B,C,t)
    for r in affine(A,B,C,t):
        assert sum(c*x[p] for c,p in zip(r,H))%2==r[-1]
    return True
if __name__=='__main__':
    count=0
    for u in range(1,801,2):
        for v in range(1,151,2):
            if gcd(u,v)==1:
                for t in range(2,5):count+=bool(check(u,v,t))
    print('parameter checks',count)
    for H in [{5,2389,13,101,109},{3413,5,37,181,109}]:
        parts=recover(H)
        print(sorted(H),len(parts),[sum(possible(*((S,T,C) if t%2 else (T,S,C)),t) for S,T,C in parts) for t in (2,3,4)])
