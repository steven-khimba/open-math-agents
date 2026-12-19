"""Exploratory rational reflections. Decimal suggests slopes, integers verify every row."""
from decimal import Decimal as D, getcontext
from math import gcd,isqrt
from fractions import Fraction
from itertools import combinations
getcontext().prec=340
cores=[b for b in range(2,61) if all(b%(p*p) for p in range(2,isqrt(b)+1))]
def seed(u,v):
    for a in range(1,101):
        for c in range(1,101):
            z=u*a*a+v*c*c
            x=isqrt(z//2)
            if 2*x*x==z:return a,c,x

def convergents(t):
    p,q,r,s=0,1,1,0
    while True:
        k=int(t//1) if t>=0 else int(t//1)-1
        p,q,r,s=r,s,k*r+p,k*s+q
        if s>10**68:return
        yield r,s
        if t==k:return
        t=1/(t-k)

def scan(b,h):
    u,v=b**3,h**3
    pt=seed(u,v)
    if not pt:return
    a,c,x=pt
    print('seed',b,h,a,c,x,file=seeds)
    scales={1,b,h,b*h,b**2,h**2,u,v,2,3,4,5,6,7,8,9,10,12,16,24,27,36,49,64,x,2*x}
    for i in [-1,1]:
        for j in [-1,1]:
            slope=(i*x/D(u).sqrt()-a)/(j*x/D(v).sqrt()-c)
            for w in scales:
                for m,n in convergents(slope*w):
                    n*=w
                    t=u*a*m+v*c*n
                    z=u*m*m+v*n*n
                    A,C,X=abs(a*z-2*m*t),abs(c*z-2*n*t),x*z
                    g=gcd(A,C,X)
                    X//=g
                    A//=g
                    C//=g
                    if X>10**110:break
                    gap=abs(u*A*A-X*X)
                    if 0<gap<2*X-1:
                        assert u*A*A+v*C*C==2*X*X
                        found.add((Fraction(gap,X),X,gap,b,A,h,C))
def block(x,d):
    for b in range(2,10001):
        a=isqrt((x*x+d-1)//b**3)
        if x*x-d<a*a*b**3<x*x+d and a*a*b**3!=x*x:return b
    return 0
found=set()
with open('dec19-conics-seeds.txt','w') as seeds:
    for b,h in combinations(cores,2):scan(b,h)
print('ratio X gap b A h C first_block_through_10000_or_zero')
for ratio,x,d,b,a,h,c in sorted(found):
    print(float(ratio),x,d,b,a,h,c,block(x,d))
