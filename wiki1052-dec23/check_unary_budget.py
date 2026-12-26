"""Small exact checks for UnaryReturnBudget.md, without assuming n exists."""
from sympy import factorint, primerange
from collections import defaultdict
from math import gcd,prod
if not __debug__: raise RuntimeError("Enable assertions")
def nu2(n):
    return int(n & -n).bit_length()-1
def strip(n,p):
    d=0
    while n%p==0:
        n//=p
        d+=1
    return n,d

unary=set()
tested=large=0
for v in primerange(3,110):
    for D in (1,2,3,4,6,8,10,12,16):
        J=nu2(D)
        b=nu2(v*v-1)-1
        by_length=defaultdict(set)
        by_W=defaultdict(set)
        for y,a in factorint(v**D+1).items():
            if y==2:continue
            y=int(y)
            M=y**int(a)
            for f in (a,a+1,a+2):
                x=y**f
                if J:
                    assert (x-1)%2**(J+1)==0
                    W,d=strip((x+1)//2,v)
                    assert pow(2*W,2*D,M)==1
                    by_W[W].add(M)
                    tested+=1
                for l in range(1,11):
                    if x%4!=1:break
                    x=(x+1)//2
                    W,d=strip(x,v)
                    if W!=1:continue
                    unary.add((v,D,y,f,l,d))
                    by_length[l].add(M)
                    m=2*D//gcd(2*D,d)
                    assert pow(2**l,m,M)==pow(2**l-1,m,M)
                    if l<=J:
                        assert (D>>J)*2**(b+l)%m==0
                        large+=1
                        if D==2**J:assert J+1<l*2**(b+l)
        for l,ms in by_length.items():
            assert (2**(2*l*D)-(2**l-1)**(2*D))%prod(ms)==0
        for W,ms in by_W.items():
            assert pow(2*W,2*D,prod(ms))==1
print(tested,'one-step cases,',len(unary),'unary returns,',large,'in the dyadic range')
print(sorted(unary)[:10])
assert (3,2,5,1,1,1) in unary and (7,2,5,2,2,1) in unary
