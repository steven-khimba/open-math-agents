"""Finite exact checks for crossing payments, telescoping and splitting."""
from fractions import Fraction
from math import gcd,prod,isqrt
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
def factor(n):
    x=2
    while n>1:
        if x*x>n:
            yield n,n
            break
        w=1
        while n%x==0:
            w*=x
            n//=x
        if w>1:yield x,w
        x+=1
def v2(n):return (n&-n).bit_length()-1
covers=prefixes=cancellations=0
for n in (6,60,90,87360,146361946186458562560000):
    X=dict(factor(n))
    assert prod(x+1 for x in X.values())==2*n
    odd=set(X)-{2}
    t={p:v2(X[p]+1) for p in odd}
    pay={p:{q:gcd(X[q],x+1) for q in odd if gcd(X[q],x+1)>1} for p,x in X.items()}
    multi={q for q in odd if sum(q in pay[p] for p in X)>1}
    bad={p for p in odd if t[p]>=9 or set(pay[p])&multi}
    for mask in range(1,256):
        up={}
        for p,q in product(odd,odd):
            if mask>>(t[p]-1)&1 and X[p]+1==X[q]<<t[p]:
                assert q not in up
                up[q]=p
        paths=[]
        for q in set(X)-set(up.values()):
            path=[q]
            while q in up:
                q=up[q]
                path.append(q)
            paths.append(path)
        assert sorted(sum(paths,[]))==sorted(X)
        k=len(paths)
        if mask==255:assert k<=2*(len(bad)+4)+1
        seen=set()
        A=Fraction(1,2)
        for path in sorted(paths,key=lambda r:X[r[0]]):
            q=path[0]
            x=X[q]
            top=X[path[-1]]
            s=sum(t[p] for p in path[1:])
            b=(x<<s)-top
            assert 0<=b<1<<s
            assert 1<=(1<<s)+b<2<<s
            assert Fraction(1,A.denominator)<=1-A<=Fraction(6*k,x+1)
            assert x+1<=6*k*A.denominator
            cancel=prod(w for p,w in pay[q].items() if X[p]<x)
            assert all(p in seen for p in pay[q] if X[p]<x)
            assert A.denominator%cancel==0
            cancellations+=cancel>1
            prev=A
            A*=prod(Fraction(X[p]+1,X[p]) for p in path)
            assert A==prev*Fraction((x+1)<<s,top)
            assert (prev.denominator//cancel*top)%A.denominator==0
            if q!=2:
                d=(x+1)>>t[q]
                assert A==prev/(1-Fraction((1<<s)+b,d<<(s+t[q])))
                if q not in bad:assert cancel==d
            seen.update(path)
            prefixes+=1
        assert A==1
        covers+=1
print("covers",covers,"prefixes",prefixes,"nontrivial cancellations",cancellations)
# The Kummer condition for primes p dividing 2^k d-c, with ell | p-1.
def prime(p):return p>=2 and all(p%q for q in range(2,isqrt(p)+1))
cases=0
for p in range(3,350,2):
    if not prime(p):continue
    for ell in range(3,p,2):
        if not prime(ell) or (p-1)%ell:continue
        for k,d in product(range(1,50),range(1,16,2)):
            if not k%ell or not d%p:continue
            c=(pow(2,k,p)*d)%p
            if not c%2:c+=p
            b=pow(2,k%ell,p)*d*pow(c,ell-1,p)%p
            assert b==pow(c*pow(2,-(k//ell),p),ell,p)
            assert sum(pow(i,ell,p)==b for i in range(1,p))==ell
            cases+=1
print("splitting congruences",cases)
