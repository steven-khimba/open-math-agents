from fractions import Fraction as F
from itertools import combinations
from math import prod,isqrt
from functools import lru_cache

TARGET=2-F(1,20000000000)
@lru_cache(None)
def base(x):
    if any(x%r==0 for r in (3,5,7,11,13,17,19,23,29,31)):
        for r in (3,5,7,11,13,17,19,23,29,31):
            if x%r==0:
                while x%r==0:x//=r
                return r if x==1 else None
    if pow(2,x-1,x)==1 and pow(3,x-1,x)==1:
        for i in range(33,isqrt(x)+1,2):
            if x%i==0:
                while x%i==0:x//=i
                return i if x==1 else None
        return x
    # Composite, with no possible prime base below 37.
    for e in range(2,x.bit_length()):
        if 37**e>x:break
        lo,hi=37,1<<((x.bit_length()+e-1)//e)
        while lo<=hi:
            m=(lo+hi)//2
            y=m**e
            if y<x:lo=m+1
            elif y>x:hi=m-1
            else:return base(m)
    return None
def run(TARGET=TARGET,blocked=()):
    stack=[((),(),(),F(1))]
    total=0; mx=0; best=F(1)
    while stack:
        X,R,P,A=stack.pop()
        total+=1
        assert A<TARGET
        H=int((2*len(R)+8)/(1-A/TARGET))+1
        mx=max(mx,H)
        if A>best:
            best=A
            bestrow=X

        last=X[-1] if X else 1
        if H<=last:continue
        for l in range(len(R)+1):
            for sub in combinations(R,l):
                if any(z%p==0 for p in blocked for z in sub): continue
                q=2*prod(sub)
                while q<=last+1:q*=2
                while q<=H+1:
                    y=q-1
                    q*=2
                    if A*(y+1)>=2*y:continue
                    p=base(y)
                    if p and p not in P:
                        stack.append((X+(y,),tuple(z for z in R if z not in sub)+(y,),P+(p,),A*F(y+1,y)))
    print('done',total,mx,best,bestrow)


def factors(x):
    r=2
    while r*r<=x:
        if x%r==0:
            power=1
            while x%r==0:
                x//=r
                power*=r
            yield r,power
        r+=1
    if x>1:yield x,x

def close(a):
    pending=[2**a]
    seen={2:2**a}
    while pending:
        for p,X in factors(pending.pop()+1):
            if p==2:continue
            if p in seen:return None
            seen[p]=X
            pending.append(X)
    n=prod(seen.values())
    if prod(x+1 for x in seen.values())==2*n:return n

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    run()
    run(2-F(1,8),[3])
    run(2-F(1,2**20),[5])
    for gap,bound in [(F(1,20000000000),F(3,10**12)),(F(1,8),F(1,100)),(F(1,2**20),F(1,13000000))]:
        assert (gap-F(2,2**38+1))/2>6*bound/(1-bound)
    for x in range(3,20000,2):
        f=list(factors(x))
        assert base(x)==(f[0][0] if len(f)==1 else None)
    sols=[(a,close(a)) for a in range(1,38) if close(a)]
    print('single supplier solutions',sols)
    assert sols==[(1,6),(2,60),(6,87360)]
