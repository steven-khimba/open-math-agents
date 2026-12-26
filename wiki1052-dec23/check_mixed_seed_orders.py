"""Finite tests of the mixed-fibre and discriminant arithmetic."""
from itertools import combinations
from math import gcd,prod
from sympy import Poly, cyclotomic_poly, factorint, symbols
x=symbols('x')
def data(d):
    primes=set(factorint(d))
    R=d//prod(primes)
    h=R*prod(p-1 for p in primes)
    return primes,R,h,(-1)**len(primes)
def first(a,b):
    A,R,h,u=a
    B,S,k,v=b
    if R!=S or u*k!=v*h: return min(R,S)
    return R*min(A^B)
def truncpower(poly,e,r):
    a=[int(poly.nth(i)) for i in range(r+1)]
    res=[1]
    while e:
        if e%2: res=mul(res,a,r)
        e//=2
        if e:a=mul(a,a,r)
    return res
def mul(a,b,r):
    out=[0]*(r+1)
    for i,c in enumerate(a):
        if c:
            for j in range(min(r-i+1,len(b))):out[i+j]+=c*b[j]
    return out
D={d:data(d) for d in range(3,1000,2)}
G={d:Poly(cyclotomic_poly(2*d,x),x) for d in D if d<202}
checked=direct=0
survivors=[]
for i,j in combinations(D,2):
    a,b=D[i],D[j]
    r=first(a,b)
    h,k=a[2],b[2]
    if j in G:
        m=h*k//gcd(h,k)
        f=truncpower(G[i],m//h,r)
        g=truncpower(G[j],m//k,r)
        assert f[:r]==g[:r] and f[r]!=g[r]
        direct+=1
    if 3*r*r*(h+k)>(3*r-1)*h*k:survivors.append((i,j))
    checked+=1
assert survivors==[(3,5)]
print('pairs, direct coefficient comparisons, survivors',checked,direct,survivors)
count=0
for m in range(1,81):
    for h in range(1,m+1):
        if m%h: continue
        for n in range(1,2*m+1):
            delta=n*n+m*m//h-m*n
            assert not (delta==1 and n%2==0 and m%2==0)
            count+=1
for m in range(4,10001,4): assert 2*m<4*(m//2)+m//4
print('parity cases, conic bounds',count,2500)
