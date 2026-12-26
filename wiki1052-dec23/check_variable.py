"""Exact tests for VariableBranching.md. Run with Python 3 and SymPy."""
from collections import Counter
from itertools import product
from math import gcd, prod
from sympy import Poly, symbols, factorint
x = symbols("x")
counts = Counter()

def vp(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def check(a, ts, ds, U, delta, ns):
    F = U*prod(d*2**t-1 for t,d in zip(ts,ds))-1
    Y = 2**a+1
    div = gcd(F,Y)
    if div == 1: return
    k = len(ts)
    T = sum(ts)
    G = Poly(U*prod(d*2**t*x**n-1 for d,t,n in zip(ds,ts,ns))-1,x)
    H = Poly(1+2**a*x**delta,x)
    K = H.gcd(G)
    if K.eval(0)<0: K=-K
    assert K.eval(0)==1
    Q,L=G.exquo(K),H.exquo(K)
    assert G.eval(1)==F and H.eval(1)==Y
    if sum(ns):
        assert K.degree() < sum(ns)
    b = [delta*t-a*n for t,n in zip(ts,ns)]
    S = sum(max(-u,0) for u in b)
    R = abs(int(L.resultant(G)))
    B, rem = divmod(R*2**S,int(abs(L.LC()))**G.degree())
    assert B and rem==0
    assert B%gcd(L.eval(1),F)==0
    counts['systems']+=1
    counts['shared']+=int(K.degree()>0)
    counts['negative shifts']+=int(S>0)
    for p,v in factorint(div).items():
        P=p**v
        w=F//P
        A2=2**(k+1)*U*w*prod(ds)
        assert B<=A2**delta*2**sum(map(abs,b))
        j=vp(delta,p)
        h,l=vp(K.eval(1),p),vp(L.eval(1),p)
        assert min(h,l)<=j
        if h<=j:
            assert B*p**j>=P
            counts['resultant branch']+=1
        else:
            assert abs(Q.eval(1))<=w*p**j
            counts['common branch']+=1
        cond2=P>A2**delta*2**sum(map(abs,b))*delta
        cond3=(2**a>2**sum(map(abs,b))*(2**(k+1)*w*delta)**delta
               and 2**a>=(4*delta)**delta)
        assert not (cond2 and cond3)
        if cond3 and sum(ns):
            counts['step bound']+=1
            assert abs(Q.eval(1))>w*delta
        counts['prime powers']+=1
        counts['repeated']+=int(v>1)
        counts['derivative loss possible']+=int(j>0)

for k in range(1,5):
    for ts in product(range(1,6),repeat=k):
        if tuple(sorted(ts))!=ts: continue
        for a in range(3,19):
            for delta in (1,2,3,5):
                ns=[(delta*t+a//2)//a for t in ts]
                check(a,ts,[1]*k,2,delta,ns)
                if delta==3: check(a,ts,[3]+[1]*(k-1),4,delta,ns)
# Pair the conjugates (1±i)/2, whose shifted product is 1/2.
for a in range(6,43,4):
    for m in (1,3,5):
        check(a,[(a-2)//4,(7*a-2)//4],[1,1],2,4*m,[m,7*m])
# P=2^a+1 possibly composite, test each prime power separately.
for a in range(5,35):
    check(a,[a],[1],2,1,[1])
    check(a,[a-1],[1],2,1,[1])
    check(a,[a+1],[1],2,1,[1])
    check(a,[a],[1],3,1,[1])
print(dict(counts))
assert all(counts[key] for key in ('shared','common branch','step bound','repeated','derivative loss possible'))
