"""Exact upper bounds after retaining only payments to 3 and whole powers."""
from check_whole import F, base, prod, lru_cache, factors

H = 10**5

@lru_cache(None)
def valid(x):
    p = base(x)
    return bool(p and p!=3)

@lru_cache(None)
def edges(x):
    return [y for y in range(2*x-1,H+1,2*x) if valid(y)
            and all(z>x for p,z in factors((y+1)//x) if p not in (2,3))]

def bound(e, skip=(), ends=()):
    @lru_cache(None)
    def score(x):
        if x in skip or not valid(x):return F(1)
        high = F(1)
        if x not in ends:
            high += F(2,H)
            for y in edges(x):
                if 1+F(2,y-1)<=high: break
                high=max(high,score(y))
        return high*F(x+1,x)
    ans=1+F(1,3**e)
    d=1
    tail=F(0)
    while 2*d<=H+1:
        k=2*d
        while k<=H+1:
            if k>2:
                ans*=score(k-1)
            k*=2
        tail+=F(8,k)
        d*=3
    tail+=F(6,d)
    return ans/(1-tail)


from itertools import combinations

def four():
    # The closure consists of 81,41,7. Only 5 is initially available.
    T=2/prod(F(x+1,x) for x in (81,41,7))
    G=T*F(994,1000)
    stack=[(7,(5,),(3,5,7,41),F(6,5),1)]
    count=mx=0
    while stack:
        last,R,P,A,h=stack.pop()
        count+=1
        assert A<G
        cutoff=int((2*(len(R)+h)+8)/(1-A/G))+1
        mx=max(mx,cutoff)
        if cutoff<=last:continue
        for l in range(len(R)+1):
            for sub in combinations(R,l):
                for i in range(h+1):
                    k=2*prod(sub)*3**i
                    while k<=last+1:k*=2
                    while k<=cutoff+1:
                        y=k-1
                        k*=2
                        if A*(y+1)>=T*y:continue
                        p=base(y)
                        if not p or p in P:continue
                        nr=tuple(z for z in R if z not in sub)
                        stack.append((y,nr+(y,),P+(p,),A*F(y+1,y),h-i))
    print('e=4 prefixes and largest cutoff',count,mx)

if __name__=='__main__':
    assert __debug__
    assert F(512,513)*(1-F(9,2999))>F(994,1000)
    for skip,e in [((5,7),4),((5,49),4),((7,11),5),((7,121),5)]:
        upper=bound(e,skip)
        print('skip',skip,'e >=',e,'upper rounded up', (upper*10**8).__ceil__(),'/ 100000000')
        assert upper<2*F(994,1000)
    four()
