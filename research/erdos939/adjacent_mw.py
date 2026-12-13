from adjacent_local import *
from fractions import Fraction as F
from itertools import product
from math import gcd
from functools import lru_cache
import re
def parse(line):
    d,r,P,o=line.split('|')
    d=int(d);assert int(o)==2
    pts=[tuple(F(x.strip()) for x in z.split(',')) for z in re.findall(r'\[([^\[\]]+)\]',P)]
    assert all(y*y==x**3-2*d*x*x+2*d*d*x for x,y in pts)
    return d,pts if len(pts)==int(r) else []
def reduction(P,q):
    if P is None or P[0].denominator%q==0:return None
    return tuple(x.numerator*pow(x.denominator,-1,q)%q for x in P)
def add(P,Q,q,d):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%q==0:return None
    s=(3*x*x-4*d*x+2*d*d)*pow(2*y,-1,q)%q if x==u else (y-v)*pow(x-u,-1,q)%q
    a=(s*s+2*d-x-u)%q
    return a,(s*(x-a)-y)%q
def mul(n,P,q,d):
    V=None
    while n:
        if n&1:V=add(V,P,q,d)
        P=add(P,P,q,d);n//=2
    return V
def multiples(P,h,q,d):
    V=[None]
    for j in range(1,h):V.append(add(P,V[-1],q,d))
    return V
@lru_cache(None)
def roots(q):
    R=[[] for _ in range(q)]
    for i in range(q):R[i*i%q].append(i)
    return R
def rhs(x,q,d):return (x*x*x-2*d*x*x+2*d*d*x)%q
def points(q,d):
    R=roots(q)
    return [None]+[(x,y) for x in range(q) for y in R[rhs(x,q,d)]]
qs=[q for q in range(3,500) if prime(q)]
def combos(table):
    for v in product(*(range(len(t)) for t in table)):yield v
def combine(v,table,q,d):
    P=None
    for j,t in zip(v,table):P=add(P,t[j],q,d)
    return P
def sat(d,G,l):
    missing={(0,)*i+(1,)+z for i in range(len(G)) for z in product(range(l),repeat=len(G)-i-1)}
    used=[]
    for q in qs:
        if d%q==0:continue
        L=points(q,d)
        if len(L)%l:continue
        H={mul(l,x,q,d) for x in L}
        H|={add(x,(0,0),q,d) for x in H}
        table=[multiples(reduction(g,q),l,q,d) for g in G]
        rem={v for v in missing if combine(v,table,q,d) in H}
        if len(rem)!=len(missing):used.append(q)
        if not rem:return used
        missing=rem
    return []
def targets(row,i,q,d):
    good=set()
    for u,w in images(row,q):
        a,b=[(u,w),(u,-w),(w,u),(w,-u)][i]
        if a==0:good.add(None);continue
        x=d*(a+b)*pow(a,-1,q)%q
        Y=roots(q)[rhs(x,q,d)]
        assert Y
        for y in Y:good.add((x,y))
    return good
def sieve(row,i,G):
    d=row[-1][i];r=len(G)
    bound=[(2,5),(3,2),(5,1),(7,1),(11,1),(13,1)]
    cert={l:sat(d,G,l) for l,e in bound}
    M=1
    for l,e in bound:
        if cert[l]:M*=l**e
    print('curve',d,'rank',r,'cert',cert,flush=True)
    tests=[]
    for q in qs:
        if q in row[0]:continue
        N=len(points(q,d));h=gcd(N,M)
        while h**r>5000:h//=next(l for l,e in bound if h%l==0)
        if h<2:continue
        f=N//h
        S={mul(f,P,q,d) for P in targets(row,i,q,d)}
        table=[multiples(mul(f,reduction(g,q),q,d),h,q,d) for g in G]
        T=mul(f,(0,0),q,d)
        live=set()
        for v in combos(table):
            P=combine(v,table,q,d)
            if P in S:live.add(v+(0,))
            if add(P,T,q,d) in S:live.add(v+(1,))
        if len(live)==2*h**r:continue
        tests.append((h,live,q))
        if not live:print('empty',q);return True
    change=True
    while change:
        change=False
        for h,A,q in tests:
            for k,B,p in tests:
                if q==p:continue
                g=gcd(h,k)
                def proj(v):return tuple(j%g for j in v[:-1])+(v[-1],)
                keep={proj(v) for v in B}
                remove={v for v in A if proj(v) not in keep}
                if remove:
                    A.difference_update(remove);change=True
                    if not A:print('incompatible',q,p);return True
    return False
if __name__=='__main__':
    data=dict(parse(line) for line in open('adjacent_gen.log'))
    for j,row in enumerate(readrows('adjacent_local.log')):
        for i in sorted(range(4),key=lambda i:len(data[row[-1][i]])):
            G=data[row[-1][i]]
            if not G or len(G)>2:continue
            if sieve(row,i,G):print('excluded',j,i,flush=True);break
        else:print('unresolved',j,flush=True)
