"""Use the Fermat quotient at a support prime to cut the dimension of exponent lifting."""
from math import isqrt,prod
from functools import lru_cache
from collections import Counter
L=5040
@lru_cache(None)
def aux(r):
    return [l for k in range(2,L+1,2) if L%k==0 for l in [k*r+1]
            if all(l%i for i in range(2,isqrt(l)+1))]
def test(row,i):
    q,p,k,s,t,*e=row
    bases=(2,q,p)
    r=bases[i]
    if L%r==0:return False
    # indices of the three signed monomials, in the order E, s, t
    grp=[(0,1,2),(0,0,2),(0,2,0),(0,2,2)][k]
    signs=(1,s,t)
    j,h=[x for x in range(3) if x!=i]
    def F(x):
        return (pow(x,r-1,r*r)-1)//r
    J,H=F(bases[j]),F(bases[h])
    if grp[j]==grp[i]:J=0
    if grp[h]==grp[i]:H=0
    if not H:j,h,J,H=h,j,H,J
    if not H:return False
    # Opposite terms have equal Fermat quotients. In the same term they sum to zero.
    slope=(1 if grp[j]!=grp[h] else -1)*J*pow(H,-1,r)%r
    intercept=(slope*e[j]-e[h])*pow(L,-1,r)%r
    live=None
    for l in aux(r):
        if l in bases:continue
        X,Y,Z=[pow(x,y,l) for x,y in zip(bases,e)]
        def valid(u,v,w):
            z=list(signs)
            for x,y,g in zip((u,v,w),bases,grp):z[g]=z[g]*pow(y,x,l)%l
            return sum(z)%l==0
        if live is not None:
            live=[v for v in live if valid(*v)]
        else:
            d=pow(r,L,l)
            if d==1:continue
            log={};x=1
            for a in range(r):log[x]=a;x=x*d%l
            assert len(log)==r and x==1
            z=list(signs)
            for x,g in zip((X,Y,Z),grp):z[g]=z[g]*x%l
            z[grp[h]]=z[grp[h]]*pow(bases[h],L*intercept,l)%l
            delta=[1]*3
            delta[grp[j]]=pow(bases[j],L,l)
            delta[grp[h]]=delta[grp[h]]*pow(bases[h],L*slope,l)%l
            live=[]
            for a in range(r):
                # Solve the linear equation for the multiplier of the r-term.
                b=log.get((z[grp[i]]-sum(z))*pow(z[grp[i]],-1,l)%l)
                if b is not None:
                    v=e.copy()
                    v[i]+=L*b;v[j]+=L*a;v[h]+=L*((slope*a+intercept)%r)
                    assert valid(*v)
                    live.append(v)
                for g in range(3):z[g]=z[g]*delta[g]%l
        if not live:return True
    return False
if __name__=='__main__':
    counts=Counter()
    for line in open('lift100.log'):
        row=list(map(int,line.split()))
        q,p,k,s,t,a,b,c=row
        D=2**(a%4)*q**(b%4)*p**(c%4)
        if D<=800:counts['prior']+=1;continue
        if p>10000 and q!=127:counts['outside']+=1;continue
        choices=[i for i in (1,2) if row[i-1]>7 and row[i-1]<=10000]
        if any(test(row,i) for i in choices):counts['excluded']+=1
        else:counts['left']+=1;print(line.strip(),flush=True)
    print(counts)
