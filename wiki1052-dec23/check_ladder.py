"""One-sided separation at successively larger denominator caps."""
from pathlib import Path
from fractions import Fraction as F

indices=list(map(int,Path(__file__).with_name('farey.log').read_text().splitlines()[0].split()))
assert indices==[2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,2203,2281,3217]
def left_gap(x,y,N):
    a,b=x,x+y
    l=r=1
    while l+r<=N:
        if x>y:
            m=(N-l)//r
            if y: m=min(m,(x-1)//y)
            l+=m*r
            x-=m*y
        else:
            m=min((N-r)//l,y//x)
            r+=m*l
            y-=m*x
    assert x>0 and y>=0 and x*r+y*l==b and l<=N and r<=N
    assert (a*l-x)%b==0 and (a*r+y)%b==0
    return F(x,l*b)

def separate(N):
    K=min(4253,2*N.bit_length()+160)
    assert K<=2203
    vals=[(1,1)]
    for i in indices:
        if i>=K: break
        vals += [((x<<i)-x,y<<i) for x,y in vals]
    gap=min(left_gap(x,y-x,N) for x,y in vals)
    return gap-F(4,2**K)

from bisect import bisect_right
from math import isqrt
def start(m):
    K=64
    vals=[F(1)]
    for i in indices:
        if i>=K: break
        vals += [x*(1-F(1,2**i)) for x in vals]
    vals.sort()
    def upper(x,j):
        b=bisect_right(vals,x)
        if b==len(vals):return 0
        eps=vals[b]-x-F(4,2**K)
        assert eps>0
        return (m-j)//eps
    def allowed(t):
        if not t&(t+1): return False
        for p in range(3,isqrt(t)+1,2):
            if t%p==0:
                while t%p==0:t//=p
                return t==1
        return True
    best=0
    count=0
    for x in range(5,upper(F(1,2),0)+1,2):
        if not allowed(x):continue
        R=F(x+1,2*x)
        for y in range(x+2,upper(R,1)+1,2):
            if not allowed(y):continue
            R2=R*F(y+1,y)
            z=upper(R2,2)
            if z<=y:continue
            count+=1
            for u in range(y+2,z+1,2):
                if not allowed(u):continue
                R3=R2*F(u+1,u)
                v=upper(R3,3)
                if v>u:best=max(best,R3.denominator*v)
    print(m,count,best,best.bit_length())
    return best
m=7
q=start(m)
for j in range(4,7):
    gap=separate(q)
    print(j,"gap positive",gap>0,"K",2*q.bit_length()+160)
    assert gap>0
    q*=((m-j)//gap)
    print('bits',q.bit_length())
assert q<2**1414
