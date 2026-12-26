"""Exact controls for Fork28 on affine prefixes with both exit residues."""
from sympy import Poly, QQ, symbols
from itertools import product
X = symbols('X')
def P(x):
    return x*x-x+1
def v(n):
    return (n & -n).bit_length()-1
def poly(f):
    return Poly(f,X,domain=QQ)
n=g=branches=0
for j in (1,7):
    p=P(X)/(3*j)
    base=[p,P(p),p**2+1,P(P(p)/7),P(p)**2+1,P((p**2+1)/2)]
    base=[poly(f) for f in base]
    for depth in (1,2,3):
        for final in (1,2):
            B=3*j
            C=1
            for i in range(depth):
                C+=B
                M=2**(v(C)-v(B))
                want=1 if i+1<depth else final
                if 2*M%3 != want:
                    M*=5
                B*=M
            assert B%3==0 and B%9 and v(B)==v(C)
            assert ((4*C-1)//3 - (4*B//3)*final)%3==0
            y=(X*X-X+C)/B
            branches+=1
            marks=[y,y**2+1,y**4+1,((y**2+1)/2)**2+1]
            if final==2:
                t=P(y)/3
                marks.extend([P(y),P(t),P(P(t)/7),t**2+1,(P(t)/7)**2+1])
            for mark in marks:
                f=poly(mark)
                for other in base:
                    assert f.gcd(other).degree()==0
                    g+=1
                for b,N in [(0,1),(1,2),(0,3),(3,3)]:
                    assert f.compose(poly(2**b*X**N)).is_irreducible
                    n+=1
print(branches,'prefixes,',n,'irreducibility checks,',g,'coprimality checks passed')
extra=0
for j,depth,final in product((1,7),(1,3),(1,2)):
    B,C=3*j,1
    for i in range(depth):
        C+=B
        M=2**(v(C)-v(B))
        if (2*M)%3!=(1 if i+1<depth else final):
            M*=5
        B*=M
    assert (4*C-1)//3%3==2
    for D in (1,5):
        y=(X*X-X+C)/B
        u=(y*y+1)/(2*D)
        t=P(u)/(3 if D==5 else 7)
        for f in (P(u),P(t),t*t+1):
            for b,N in ((0,1),(1,2),(0,3)):
                assert poly(f).compose(poly(2**b*X**N)).is_irreducible
                extra+=1
print(extra,'odd-length prefix extensions passed')
from math import isqrt
candidates=[]
for j in range(1,100000,6):
    a=12*j+3
    for r in range(1,isqrt(a)+1,2):
        if a%r: continue
        z=(a//r+r)//2
        for u in {z-r,r-z}:
            m,rem=divmod(z*(2*u+z),12*j)
            if rem or m<=0 or v(m)!=v(1+3*j): continue
            candidates.append((j,u,z,m))
print('first side split checks for J=1 mod 6 below 100000:',len(candidates),candidates[:5])
