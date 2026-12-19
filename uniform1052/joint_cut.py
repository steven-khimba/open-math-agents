"""Weighted search before the next unknown base, then recover q."""
from weighted_joint import *
from unpaired_two import finish
def cuts(p,roots,a,b,r,seen,paid,low,high,stats,mode,y=None):
    n=len(roots)
    base=n*(n+1)//2
    stack=[(seen,a,b,r,roots,paid,(0,)*n)]
    while stack:
        seen,a,b,r,L,used,ypaid=stack.pop()
        stats['states']+=1
        if a<=b or r<base:continue
        H=r*a//(a-b)+1
        if H<=seen:continue
        if H>=low:
            stats[mode+' cuts']+=1
            yield seen,a,b,r,L,used,min(high,H),ypaid
        H=min(H,high-1)
        if H<=seen:continue
        for i,S in enumerate(L,1):
            left=r-base
            if left<i:break
            if mode=='chain':
                debt=H.bit_length() if i==n else 3-used[i-1] if i==n-1 else 0
            elif mode=='fork':
                debt=H.bit_length() if i==n else 1-used[i-1] if i>=n-2 else 0
            else:
                debt=1-used[i-1] if i>=n-1 else 0
            # At the second fork cut, the last two groups can also pay y.
            ymax=(H.bit_length() if i==n else 1-ypaid[i-1] if i==n-1 else 0) if y else 0
            for k in range(ymax+1):
                extra=(y,)*k
                if k and 2*y**k>H+1:break
                for x,ch,h,w in lib['next_vertices'](p,debt,{p,y},S+extra,seen,H):
                    if ch.count(y)!=k or i*w>left:continue
                    aa=a*x**i
                    bb=b*(x+1)**i
                    if aa<=bb:continue
                    sub=tuple(q for q in S if q not in ch)+(x,)
                    new=used[:i-1]+(used[i-1]+h,)+used[i:]
                    stack.append((x,aa,bb,r-i*w,L[:i-1]+(sub,)+L[i:],new,ypaid[:i-1]+(ypaid[i-1]+k,)+ypaid[i:]))
def recover(p,y,row,stats):
    seen,a,b,r,L,used,H,ypaid=row
    n=len(L)
    # Weighted product fixes the unique factor of y consumed after the first cut.
    N=prod(prod(S)**i for i,S in enumerate(L,1))<<r
    if y:
        # Groups preceding p pay it twice and receive one y from p.
        N*=p**(2*n-1-sum(i*h for i,h in enumerate(used,1)))
        D=y**(n+1+sum(i*h for i,h in enumerate(ypaid,1)))
        assert N*b==a*D
    else:
        D=p**(3+sum(i*h for i,h in enumerate(used,1)))
        assert N*b==a*D
    v=prod(prod(S) for S in L)
    den=p**sum(used)
    if y:
        v*=p**2
        den*=y**(1+sum(ypaid))
    for cost in range(n,r-n*(n-1)//2+1):
        u=F(v<<cost,den)
        if u<=max(seen,p*p,524288):continue
        assert cost**2<524288
        for q in range(max(int(u)-cost,seen+1,p*p+1,524289),min(H,int(u))+1):
            if q>=u or not prime(q):continue
            if (u/q)**n < F(a,b) or u/q>F(a,b):continue
            stats['possible']+=1
            yield q
def run(n,fork):
    stats=Counter()
    for p,P,R,t,m,A in starts(n):
        low=max(524289,p*p+1)
        if fork:low=isqrt(p*low)+1
        stats['starts']+=1
        roots=tuple(tuple(r for r in R if g%r==0) for g in P)
        for row in cuts(p,roots,t,p**3,m,2*p-2,(0,)*n,low,p**(2 if fork else 3)-1,stats,'fork' if fork else 'chain'):
            if not fork:
                yield from recover(p,None,row,stats)
                continue
            seen,a,b,r,L,used,H,ypaid=row
            for cost in range(1,(r-n*(n-1)//2)//n+1):
                u=F(p**(2+used[-1]),prod(L[-1])<<cost)
                for y in range(max(seen+1,low,int(u)+1),min(H,int(u)+cost)+1):
                    if not prime(y):continue
                    U=y/u
                    T=F(a,b)/U**n
                    rem=r-n*cost
                    if T<=1 or (T-1)*y>T*rem:continue
                    stats['leaves']+=1
                    if not finish(p,y,U,L[-1],cost,y,0,1,used[-1],{p,y},stats):continue
                    stats['passed']+=1
                    for row2 in cuts(p,L[:-1],T.numerator,T.denominator,rem,y,used[:-1],max(524289,p*p+1),p**3-1,stats,'stem',y):
                        yield from recover(p,y,row2,stats)
    print('complete',n,fork,stats,flush=True)
if __name__=='__main__':
    import sys
    for args in sys.argv[1:]:
        assert args[-1] in 'cf' and 2 <= int(args[:-1]) <= 10
        for q in run(int(args[:-1]),args[-1]=='f'):print('entry',q)
