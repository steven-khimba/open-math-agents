from math import prod, gcd
from sympy import primerange, factorint
def odd(n): return n//(n&-n)
def mersenne(q): return q&(q+1)==0
def split(p,e):
    rs=sorted(factorint(e))
    return [q for q in rs for _ in range(factorint(e)[q])]
def F(x,r): return (x**r+1)//(x+1)
if not __debug__: raise RuntimeError
rows=layers=clean=0
for p in primerange(3,240):
    for e in range(3,100,2):
        if (p**e).bit_length()>105: continue
        fac=factorint(odd(p**e+1))
        bad=prod(q**v for q,v in fac.items() if v>1 or not mersenne(q))
        rs=split(p,e)
        m=1
        pure=[]
        for r in rs:
            L=F(p**m,r)
            if gcd(L,bad)==1:
                pure.append((r,m))
                assert r==rs[0] and (p%4==1 or r%4==3)
                clean+=1
            else:
                assert gcd(L,bad)>=r
            layers+=1
            m*=r
        if p%4==1: assert len(pure)<=1
        else: assert all(y!=r*x for r,x in pure for _,y in pure)
        assert bad*rs[0]>=e
        if p%4==3 and rs[0]%4==1: assert bad>=e
        rows+=1
print(rows,'rows',layers,'layers',clean,'clean')
def v(x): return (x&-x).bit_length()-1
tests=0
for r in primerange(3,90):
    for x in range(5,60,4):
        for y in range(x+4,100,4):
            assert v(F(y,r)-F(x,r))==v(y-x)+v(r-1)-1
            tests+=1
print(tests,'divided differences')
assert all(F(x**3,3)%7==3 for x in range(7) if F(x,3)%7==0)
print('modulo seven checked')
