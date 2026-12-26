from itertools import product
from math import prod
from sympy import Poly, symbols, resultant, factor_list
from collections import Counter
counts=Counter()
def lift(x,steps):
    for o in steps:
        x=o*x-1
    return x
def runs(n):
    for i in range(n+1):
        yield from product([2,4,6],repeat=i)
for trunk,left,right in product(runs(3),runs(2),runs(2)):
    if not trunk: continue
    const=lift(lift(-1,left)*lift(-1,right),trunk)
    D=prod(trunk+left+right)
    assert abs(const-1)<=8*D
    ok=not left and not right and all(o==2 for o in trunk)
    assert (const==1)==ok
    for b,c in [(1,1),(3,5),(5,7)]:
        w=(8*D*b*c).bit_length()
        q,r=(b<<w)-1,(c<<(w+1))-1
        X=lift(lift(q,left)*lift(r,right),trunk)
        assert ((X-1)%2**w==0)==ok
        counts['forks']+=1
        if ok:
            assert X==1+2**len(trunk)*(q*r-1)
            counts['rigid']+=1
z=symbols('z')
for m,n,l,b,c,r,s in product(range(1,4),range(1,4),[1,2],[1,3],[1,5],[-1,0,1],[-1,0,1]):
    u=max(0,-r,-s,-r-s)
    P=Poly(2**u+(b*c*2**(u+l+r+s))*z**(m+n)-b*2**(u+l+r)*z**m-c*2**(u+l+s)*z**n,z)
    t=12
    X=1+2**l*((b*2**(m*t+r)-1)*(c*2**(n*t+s)-1)-1)
    assert P.eval(2**t)==2**u*X
    for k,j in [(3,-5),(4,6),(5,0)]:
        H=Poly(2**max(j,0)*z**k+2**max(-j,0),z)
        assert H.eval(2**t)==(2**(k*t+j)+1)*2**max(-j,0)
        factors=[f for f,e in factor_list(P)[1] if f.count_roots(0,2**t)>0]
        assert factors
        L=factors[0]
        R=int(resultant(L,H,z))
        A=abs(int(L.eval(2**t)))
        assert R and X%(A//(A & -A))==0
        from math import gcd
        assert R%gcd(int(L.eval(2**t)),int(H.eval(2**t)))==0
        counts['resultants']+=1
print(dict(counts))
