"""Finite algebra and combinatorics only. Vojta and asymptotic claims are not tested."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from random import Random
from itertools import product
from sympy import Poly, symbols, QQ

cnt=Counter()
rng=Random(1052)
T=symbols('T')
for p in (2,3,5,7,13,31):
    for d in (1,2,4,8,16,32):
        for m in range(1,21):
            two=m&-m
            if d%two: continue
            u=m//two
            assert gcd(u,d)==1
            assert Poly(1+p**d*T**m,T,domain=QQ).is_irreducible
            cnt['irreducible binomials']+=1
# Outside the exponent condition the same claim can fail.
assert not Poly(1+3**3*T**3,T,domain=QQ).is_irreducible

def segment(edges):
    a,c=F(1),F(1)
    for i,d in edges:
        c+=F(d,i)/a
        a*=F(i,d)
    return a,c

for _ in range(4000):
    v=rng.randrange(2,10000)
    vals=[v]
    edges=[]
    for pos in range(rng.randrange(1,11)):
        d=gcd(v+1,rng.randint(1,500))
        i=rng.randrange(1,30)
        v=i*(v+1)//d
        edges.append((i,d))
        vals.append(v)
    j=rng.randrange(len(edges))
    a,c=segment(edges[:j])
    h,w=segment(edges[j+1:])
    R=vals[0]/c
    Z=vals[j+1]/w
    assert a*c*(R+1)==vals[j]+1
    assert h*w*(Z+1)==vals[-1]+1
    i,d=edges[j]
    assert (i*(a*c).numerator*(R+1).numerator)%vals[j+1]==0
    assert ((h*w).numerator*(Z+1).numerator)%(vals[-1]+1)==0
    cnt['paths with an arbitrary omitted edge']+=1
    if c.denominator>1 or w.denominator>1:cnt['fractional offsets']+=1
    # Reduction modulo the entire numerator, including repeated prime factors.
    x,y=Z.numerator,Z.denominator
    deg=rng.randint(1,10)
    coefficients=[rng.randint(-100,100) for dummy in range(deg+1)]
    def f(u,b):
        return sum(t*u**k*b**(deg-k) for k,t in enumerate(coefficients))
    assert (f(x,y)-y**deg*f(-1,1))%(x+y)==0
    cnt['homogeneous specialisations']+=1

# Positive relative size subtree. Forced levels conserve mass.
# Mark each branch as leaving a positive complementary factor.
# For an edge from a later unary vertex allow a loss as well.
minimum=None
for size in range(1,8):
    for parents in product(*(range(v) for v in range(1,size))):
        kids=[[] for _ in range(size)]
        depth=[0]
        for v,p in enumerate(parents,1):
            kids[p].append(v)
            depth.append(depth[p]+1)
        cnt['increasing trees']+=1
        conserving=3 if len(kids[0])==1 else 2
        if any(not kids[v] and depth[v]<conserving for v in range(size)):continue
        loss=[0]
        for p in parents:
            loss.append(loss[p]+int(len(kids[p])>1 or depth[p]>=conserving))
        if max(loss)>=2:
            cnt['trees allowing two losses']+=1
            assert size>=6
            if minimum is None:minimum=(size,parents,loss)
assert minimum[0]==6
print(dict(cnt))
print('first permissible abstract tree (size, parents, maximum losses per path):',minimum)

# Factor each row separately. Repeated copies within a row and pairwise
# overlaps between rows bound the loss in their product's radical.
from sympy import factorint
from functools import lru_cache

@lru_cache(maxsize=None)
def radical(x):
    return int(prod(factorint(x)))

def check_union(rows):
    Rs=[radical(x) for x in rows]
    union=prod(set().union(*(set(factorint(x)) for x in rows)))
    pairs=prod(gcd(r,t) for i,r in enumerate(Rs) for t in Rs[:i])
    internal=prod(x//r for x,r in zip(rows,Rs))
    assert prod(rows)%union==0
    assert (union*pairs*internal)%prod(rows)==0
    cnt['joint products']+=1
    if prod(Rs)>union:cnt['products with overlapping support']+=1

for _ in range(400):
    rows=[]
    for base in rng.sample([2,3,5,7,11,13],2):
        x=base**rng.choice([1,2,4,8])+1
        rows.append(x)
        chunks=[1,1,1]
        for p,a in factorint(x).items():
            for _ in range(a):chunks[rng.randrange(3)]*=int(p)
        assert prod(chunks)==x
        rows.extend(m**rng.randint(1,2)+1 for m in chunks if m>1)
    check_union(rows)
print('joint products:',cnt['joint products'],'with overlaps:',cnt['products with overlapping support'])
