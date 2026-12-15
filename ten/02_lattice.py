"""Simultaneous minimax and reverse-greedy computation across each subset lattice."""
from math import gcd
from sympy import primerange
def trial(xs):
    n=1<<len(xs)
    num=[1]*n;den=[2]*n
    d=[1]*n;g=[1]*n;m=[1]*n
    count=bad=0;worst=1;w=None
    for s in range(1,n):
        b=s&-s;t=s-b
        x=xs[b.bit_length()-1]
        a=num[t]*(x+1);o=den[t]*x
        c=gcd(a,o)
        num[s]=a//c;den[s]=o//c
        if a>=o:continue
        count+=1
        d[s]=(o-a)//c
        h=s
        dm=mm=None
        while h:
            b=h&-h;h-=b;t=s-b
            if dm is None or d[t]<dm:dm=d[t];gb=g[t]
            if mm is None or m[t]<mm:mm=m[t]
        g[s]=max(d[s],gb);m[s]=max(d[s],mm)
        if g[s]>m[s]:
            bad+=1
            if g[s]/m[s]>worst:
                worst=g[s]/m[s]
                w=([x for i,x in enumerate(xs) if s>>i&1],d[s],m[s],g[s])
    print(xs,count,bad,w,flush=True)
pr=list(map(int,primerange(3,62)))
for replacement in ({},{3:9},{5:625},{3:27,5:25},{7:49,11:121}):
    trial(sorted(replacement.get(p,p) for p in pr))
trial([3,5,7,11,13,17,19,31,37,43,61,73,79,109,157,313,337,673])
