from sympy import isprime, perfect_power, factorint
from math import gcd
from functools import lru_cache
import sys
U=int(sys.argv[1])
@lru_cache(None)
def base(x):
    assert x < 2**64,x
    if isprime(x):return x
    v=perfect_power(x)
    return int(v[0]) if v and isprime(v[0]) else None
stats=[0,0,0]
def forced(H,pending):
    candidates=set()
    for p in pending:
        e,y=2,p*p
        while y<=1+e*(p+1)*H:
            x=y
            while x%2:
                if x<=H:candidates.add(x)
                x=(x+1)//2
            e+=1;y*=p
    return sorted(candidates)
def go(N,D,last,used,ends,pending,u,n,ev,seen):
    stats[0]+=1
    if N>=2*D:
        if N==2*D and ev:
            f=factorint(n)
            if all(p**e in seen for p,e in f.items()):print("solution",n)
        return
    if any(N%(p*y)==0 for y in ends for p in (base(y),)):return
    if ev:
        remaining=(D&-D).bit_length()+1-(N&-N).bit_length()
        if remaining<=0 or remaining<len(pending):return
    if ev and not u and last>=13:
        t=D//gcd(D,N)
        if t & (t-1):return
    stops=u+sum(i>last for i in [3,5,9,13])
    # Odd payments still in transit to ends beyond the current prefix
    w=N//gcd(N,D)
    w//=w&-w
    if w>1 and not ev:
        pending=pending|set(factorint(w))
    if len(pending)>stops:return
    H=1+(12*stops+2*(not ev))*D//(2*D-N)
    stats[1]=max(stats[1],H)
    last_paid=ev and last>=13 and u==1
    if H>10**7 and stops>len(pending) and not last_paid:
        print('wide',H,seen,pending,u,ev);raise RuntimeError
    if not ev:
        x=1<<max(last.bit_length(),(N&-N).bit_length()-2+len(pending))
        while x<=H:
            go(N*(x+1),D*x,x,used,ends,pending,u,n*x,True,seen+[x])
            x*=2
    if len(pending)==stops:
        xs=forced(H,pending)
    elif last_paid:
        t=D//gcd(N,D)
        m=2*(t//(t&-t))
        xs=range(((last+1)//m+1)*m-1,H+1,m)
    else:
        xs=range(last+1+(last%2),H+1,2)
    for x in xs:
        if x<=last:continue
        if (x+1)//2 in ends:continue
        p=(x+1)//2
        paid=not isprime(p)
        if paid and not u or (ev and u<=1 and last>=13 and not paid):continue
        if paid and u==1 and ev and last>=13:
            t=D//gcd(D,N)
            if (x+1)%(t//(t&-t)):continue
        if not paid and p>7 and p in used:continue
        r=base(x)
        if not r or r in used:continue
        if len(pending)==stops and not pending:continue
        y=x;S=used;L=seen;v=n;A=N;B=D
        while r and r not in S:
            S=S|{r}; L=L+[y]; v*=y; A*=y+1; B*=y
            if A>2*B or (ev and (A&-A)>2*(B&-B)):break
            if not (pending & (S-{r})) and not (r in pending and y==r):
                if not paid and p>7 and p in S:break
                P=(pending-{r})|({p} if not paid and p>7 else set())
                stats[2]+=1
                go(A,B,x,S,ends|{y},P,u-paid,v,ev,L)
            y=2*y-1
            r=base(y)
go(1,1,1,set(),set(),set(),U,1,False,[])
print('stats',stats)
