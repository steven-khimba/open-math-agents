"""Exact vertex enumeration and rational upper bounds, p=101/100."""
from fractions import Fraction as F
from itertools import combinations,product
from functools import lru_cache
from sympy import Matrix
if not __debug__:raise RuntimeError('Assertions required')
@lru_cache(None)
def root(x):
    assert 0<=x<=2
    lo,hi=0,2*10**10
    while hi-lo>1:
        m=(lo+hi)//2
        if m**100*x.denominator <= x.numerator*10**1000:lo=m
        else:hi=m
    return F(lo,10**10),F(hi,10**10)
def up(x):return x*root(x)[1]
q=1/(2*root(F(2))[0]-1)
def dot(a,b):return sum(i*j for i,j in zip(a,b))
@lru_cache(None)
def vertex(rows):
    a=Matrix([r[:-1] for r in rows])
    if a.det()==0:return None
    return tuple(map(F,a.inv()*Matrix([r[-1] for r in rows])))
def vertices(rows):
    for group in combinations(rows,len(rows[0])-1):
        p=vertex(group)
        if p and all(dot(r,p)<=r[-1] for r in rows):yield p
# x >= y >= z >= w >=0. Prefix bound and 2x+y<=1.
base=[(-1,1,0,0,0),(0,-1,1,0,0),(0,0,-1,1,0),(0,0,0,-1,0),
 (2,1,0,0,1),(1,2,0,0,1),(1,1,2,0,1),(1,1,1,2,1)]
b3=[(1,1,3,0,1),(20,40,20,0,21)]
b4=[(1,1,1,3,1),(20,20,40,20,21)]
best=(F(0),)
for a,b in product(b3,b4):
    # Tail mass R=1-x-y-z-w. k full w's then geometric.
    for k in range(25):
        rows=base+[a,b,(1,1,1,k+2,1)]
        if k<24:rows.append((-1,-1,-1,-k-3,-1))
        for pt in set(vertices(rows)):
            x,y,z,w=pt
            rem=1-sum(pt)-k*w
            val=sum(map(up,pt))+k*up(w)
            # final unbounded range R>=25w: bound tail by R*w^.01
            # use geometric if k=0,...,23. For k=24 cap w<=1/26
            val+=q*up(rem) if k<24 else rem*root(F(1,26))[1]
            best=max(best,(val,pt,k))
    # R<=w
    for pt in set(vertices(base+[a,b,(-1,-1,-1,-2,-1)])):
        best=max(best,(sum(map(up,pt))+q*up(1-sum(pt)),pt,-1))
print('unmarked',best[1:],float(best[0]),float(root(F(1,5))[0]))
assert best[0]<F(984,1000)<root(F(1,5))[0]
a=F(46,100)
c=F(18,100)
marked=max([up(a)+q*up(1-a)]+[up(b)+up(c)+q*up(1-b-c) for b in (a,F(1,2))])
def down(t):return t*root(t)[0]
col=down(F(2,5))+3*down(F(1,5))
assert marked<F(986,1000)<root(F(1,4))[0]
assert q<F(9865,10000)<col
print('marked',float(marked),'vs',float(root(F(1,4))[0]),'double self',float(q),'vs',float(col))
for d in (2,3):
    for triple in product(range(1,d+1),repeat=3):
        if sum(triple)<=2*d+1:
            i,j,k=triple
            assert F(1,3*i)+F(1,3*j)+F(1,k)>=F(2,d)
print('curve endpoints and margins passed')
