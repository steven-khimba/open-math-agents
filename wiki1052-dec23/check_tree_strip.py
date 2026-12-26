"""Finite exact arithmetic controls for TreeStrip.md."""
from math import gcd
from itertools import product
from fractions import Fraction as F
counts=[0]*4
def shapes(n):
    if n==0: yield ()
    for k in range(1,n+1):
        for f in shapes(k-1):
            for rest in shapes(n-k):
                yield (f,)+rest
def test(f,h):
    it=iter(h)
    def rec(f):
        j=next(it)
        q=[0]*j+[1 if j else 2]
        for child in f:
            p=rec(child)
            r=[0]*(len(q)+len(p)-1)
            for i,a in enumerate(q):
                for k,b in enumerate(p): r[i+k]+=a*b
            q=r
        q[0]-=1
        return q
    p=rec(f)
    g=gcd(*h)
    n=len(p)-1
    assert n==sum(h) and p[0]%2
    assert all(i%g==0 for i,c in enumerate(p) if c)
    # Necessary symmetry for roots on one circle
    c=abs(F(p[0],p[-1]))
    same=all(abs(p[i])**n*c**(2*i)==abs(p[n-i])**n*c**n for i in range(n+1))
    if n==g: assert same
    counts[0]+=1
    counts[1]+=int(not same)
for n in range(1,7):
    for f in shapes(n-1):
        for h in product(range(3),repeat=n):
            if sum(h): test(f,h)
# Laurent weights a+b sqrt(2), reduction modulo (1+y/x+xy)^j
def sign(a,b):
    if a*b>=0: return (a+b>0)-(a+b<0)
    return (1 if a>0 else -1)*(1 if a*a>2*b*b else -1)
terms={(0,0):1}
for j in range(1,4):
    new={}
    for (a,b),c in terms.items():
        for key in [(a,b),(a-1,b+1),(a+1,b+1)]: new[key]=new.get(key,0)+c
    terms=new
    for i,k in product(range(-4,5),repeat=2):
        rem={(i,k):1}
        quo={}
        while True:
            bad=next(((a,b) for a,b in rem if sign(a,b)<0 or sign(a-j,b-j)>=0),None)
            if bad is None: break
            a,b=bad
            c=rem[bad]
            if sign(a,b)>=0: a-=j; b-=j
            quo[a,b]=quo.get((a,b),0)+c
            for (u,v),z in terms.items():
                key=(a+u,b+v)
                rem[key]=rem.get(key,0)-c*z
                if not rem[key]: del rem[key]
            counts[2]+=1
        recon=rem.copy()
        for (a,b),c in quo.items():
            for (u,v),z in terms.items():
                key=(a+u,b+v)
                recon[key]=recon.get(key,0)+c*z
        assert {k:v for k,v in recon.items() if v}=={(i,k):1}
        counts[3]+=1
print('tree shapes and rates, failed circle tests, Laurent steps, reductions',counts)

