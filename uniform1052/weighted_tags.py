from weighted_prefix import *
from math import prod
def tags(n,A,R,hi):
    # product of weighted roots divided by product of nonbinary roots
    cap=(hi*(2/A)**(n-1))//(1<<(n*(n-1)//2))
    def visit(i,P,left):
        if i==len(R):
            yield P
            return
        r=R[i]
        yield from visit(i+1,P,left)
        for a in range(n):
            if left<1:break
            yield from visit(i+1,P[:a]+(P[a]*r,)+P[a+1:],left)
            left//=r
    yield from visit(0,(1,)*n,cap)
if __name__=='__main__':
    for n in range(3,6):
        stats=Counter()
        for lo,hi,A,R in prefixes():
            for P in tags(n,A,R,hi):
                stats['assignments']+=1
                m=sum((i+1) for i in range(n))
                t=prod(r**(i+1) for i,r in enumerate(P))<<m
                d=max(0,(lo**3//t).bit_length()-1)
                t<<=d
                while t<lo**3:t*=2
                while t<hi**3*(2/A)**n:
                    stats['windows']+=1
                    t*=2
        print(n,stats,flush=True)
