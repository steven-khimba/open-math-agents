"""Exact rational polytope clipping for the ranked payments."""
from fractions import Fraction as F
from math import gcd
from functools import lru_cache

if not __debug__: raise RuntimeError("Enable assertions")
N=1000
@lru_cache(None)
def root(x):
    assert 0<=x<=2
    m=int(float(x)**(1/N)*10**12)
    lo,hi=max(0,m-2),m+2
    assert lo**N*x.denominator <= x.numerator*10**(12*N) < hi**N*x.denominator
    while hi-lo>1:
        m=(lo+hi)//2
        if m**N*x.denominator <= x.numerator*10**(12*N):lo=m
        else:hi=m
    return F(lo,10**12),F(hi,10**12)
def up(x):return x*root(x)[1]
q=1/(2*root(F(2))[0]-1)
# Homogeneous integer vertices (numerators, common denominator).
def dot(a,b):return sum(i*j for i,j in zip(a,b))
@lru_cache(None)
def rank(rows):
    basis={}
    for v in rows:
        for i in sorted(basis):
            if v[i]:
                t=basis[i]
                v=tuple(t[i]*a-v[i]*b for a,b in zip(v,t))
        if any(v):basis[next(i for i,a in enumerate(v) if a)]=v
    return len(basis)
def clip(poly,row):
    val={v:dot(v,row) for v in poly}
    pos=[v for v in poly if val[v]>0]
    neg=[v for v in poly if val[v]<0]
    out={v:active|{row} if val[v]==0 else active for v,active in poly.items() if val[v]<=0}
    for v in pos:
        for w in neg:
            active=poly[v]&poly[w]
            if len(active)<len(row)-2 or rank(frozenset(active))<len(row)-2:continue
            t=tuple(val[v]*b-val[w]*a for a,b in zip(v,w))
            g=gcd(*t)
            key=tuple(i//g for i in t)
            out[key]=out.get(key,set())|active|{row}
    return out
def simplex(n):
    rows=[tuple(-int(i==j) for j in range(n+1)) for i in range(n)]+[(1,)*n+(-1,)]
    return {tuple(int(j==i or j==n) for j in range(n+1)):set(rows)-{rows[i]} for i in range(n+1)}
def setup(n,marked):
    poly=simplex(n)
    for i in range(n):
        poly=clip(poly,(1,)*i+(2,)+(0,)*(n-i-1)+(-1,))
        if i:poly=clip(poly,(0,)*(i-1)+(-1,1)+(0,)*(n-i-1)+(0,))
    if not marked:poly=clip(poly,(2,1)+(0,)*(n-2)+(-1,))
    else:poly=clip(poly,(-5,)+(0,)*(n-1)+(2,))
    polys=[poly]
    for i in range(2 if marked else 3,n):
        rows=[(1,)*(i-1)+(2,1)+(0,)*(n-i-1)+(-1,),
              (2,)*(i-2)+(3,2,1)+(0,)*(n-i-1)+(-2,)]
        polys=[clip(P,r) for P in polys for r in rows]
    return polys
def verify(n,marked):
    best=(F(0),)
    for poly in setup(n,marked):
        for k in range(25):
            # R<=2w for k=0, else (k+1)w<=R<=(k+2)w except final range
            P=poly
            if k:P=clip(P,(1,)*(n-1)+(k+2,-1))
            if k<24:P=clip(P,(-1,)*(n-1)+(-k-3,1))
            for v in P:
                a=tuple(F(z,v[-1]) for z in v[:-1])
                rem=1-sum(a)-k*a[-1]
                assert rem>=0
                val=sum(map(up,a))+k*up(a[-1])
                val+=q*up(rem) if k<24 else up(rem+24*a[-1])*root(F(1,25))[1]-24*up(a[-1])
                best=max(best,(val,a,k))
    print(n,marked,float(best[0]),best[1:],float(root(F(1,4 if marked else 5))[0]),flush=True)
    return best[0]

if __name__=='__main__':
    assert verify(5,False)<F(998390,10**6)<root(F(1,5))[0]
    a=F(2,5)
    capped=up(a)+q*up(1-a)
    assert max(capped,verify(3,True))<F(99857,10**5)<root(F(1,4))[0]
    col=a*root(a)[0]+(1-a)*root(F(1,5))[0]
    print('small leading residual',float(capped),'double self',float(q),'vs',float(col))
    assert q<F(99864,10**5)<col
