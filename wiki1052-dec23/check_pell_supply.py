"""Finite tests of the Pell descent and of the support-to-path argument."""
from collections import Counter,defaultdict
from math import gcd,isqrt,prod
from sympy import factorint,primerange,isprime
if not __debug__:raise RuntimeError('Assertions required')
C=Counter()
def split(x):
    f=factorint(x)
    d=prod(p for p in f if f[p]%2)
    y=isqrt(x//d)
    assert d*y*y==x
    return d,y
seen={}
for q in primerange(3,240):
    for i in range(1,6):
        x=q**i
        D,y=split(x*x+1)
        if D==2:
            assert q%8 in (1,7)
            C['D=2']+=1
        else:
            assert seen.setdefault(D,q)==q
        C['prime powers']+=1
for x in range(2,70):
    D,y=split(x*x+1)
    if D==2:continue
    z,w=x,y
    for _ in range(6):
        z,w=(2*x*x+1)*z+2*D*x*y*w,(2*x*x+1)*w+2*x*y*z
        r=abs(z+2*x*(x*z-D*y*w));s=abs((2*x*x+1)*w-2*x*y*z)
        assert 0<r<z and r*r+1==D*s*s and gcd(x,r)==gcd(x,z)>1
        C['descents']+=1
# X_j + Y_j sqrt(2) = (1 + sqrt(2))^j
A=[1,1]
for j in range(2,1200):A.append(2*A[-1]+A[-2])
for j in primerange(3,1200):
    for q in primerange(3,2500):
        if A[j]%q:continue
        assert (q-1)%j==0 and q%8 in (1,7)
        C['prime index factors']+=1
for m in range(3,1200,2):
    for j in factorint(m):
        assert A[m]%A[j]==0
        C['index divisibilities']+=1
# Artificial networks use actual p+1 factors, then force q exponents by counting.
for X in [200,500,1000,2000,4000,8000]:
    incoming=defaultdict(set)
    for p in primerange(X,2*X):
        for q in factorint(p+1):
            if q>2 and q<100:incoming[q].add(p)
    for cap in [2,3,4,5,6,7]:
        endpoints=set();edges={}
        for q,P in incoming.items():
            e=min(cap,len(P))
            D,_=split(q**(e if e%2==0 else 1)+1)
            edges[q]=set(factorint(D))-{2}
            for r in edges[q]:
                assert pow(q,e,r)==r-1
                if q in endpoints or r in endpoints:continue
                choices=P-endpoints-{r,q}
                if choices:
                    endpoints.update([min(choices),q,r]);break
        assert len(endpoints)%3==0
        for q,P in incoming.items():
            if q not in endpoints and len(P)>len(endpoints)+1:
                assert edges[q]<=endpoints
                C['covered neighbourhoods']+=1
        C['networks']+=1
print(dict(C))
