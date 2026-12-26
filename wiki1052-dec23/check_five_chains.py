"""Upper bounds for odd a with only 5 split. Run with assertions enabled."""
from check_whole import F, base, prod, lru_cache, factors

H = 10**6
G = 2-F(1,10**9)
fixed = (3,7,13,19,31)

@lru_cache(None)
def valid(x):
    p = base(x)
    return bool(p and p!=5 and (p not in fixed or p==x) and (x==3 or x%3==1))

@lru_cache(None)
def edges(x):
    return [y for y in range(2*x-1,H+1,2*x) if valid(y)
            and all(z>x for p,z in factors((y+1)//x) if p not in (2,5))]

def bound(e, skip=(), ends=()):
    @lru_cache(None)
    def score(x):
        if x in skip or not valid(x):return F(1)
        high = F(1)
        if x!=3 and x not in ends:
            high += F(2,H)
            for y in edges(x):
                if 1+F(2,y-1)<=high: break
                high=max(high,score(y))
        return high*F(x+1,x)
    ans=1+F(1,5**e)
    d=1
    tail=F(0)
    while 2*d<=H+1:
        k=2*d
        while k<=H+1:
            if k>2:
                ans*=score(k-1)
            k*=2
        tail+=F(8,k)
        d*=5
    tail+=F(5,d)
    return ans/(1-tail)


def small(e):
    # Remove the whole closure of 5, including its internal returns.
    values = (3,19,31) if e==2 else (3,7,13,19,31)
    roots = tuple(x for x in values if x not in (3,7))
    bases = fixed+(5,)+(() if e==2 else (79,157,313))
    limit = F(25,16) if e==2 else F(125,64)
    stack=[(31,roots,bases,prod(F(x+1,x) for x in values),e//2)]
    count=mx=0
    while stack:
        last,R,P,A,h=stack.pop()
        count+=1
        assert A<limit*(1-F(1,2**100))
        cutoff=int((2*(len(R)+h)+8)/(1-A/(limit*(1-F(1,2**100)))))+1
        mx=max(mx,cutoff)
        if cutoff<=last:continue
        from itertools import combinations
        for l in range(len(R)+1):
            for sub in combinations(R,l):
                for i in range(h+1):
                    k=2*prod(sub)*5**i
                    while k<=last+1:k*=2
                    while k<=cutoff+1:
                        y=k-1
                        k*=2
                        if i and h==i and y<207:continue
                        if i and e==2 and y%120!=19:continue
                        if y%3!=1 or A*(y+1)>=limit*y:continue
                        p=base(y)
                        if not p or p in P:continue
                        nr=tuple(z for z in R if z not in sub)
                        if not (e==2 and i):nr+=(y,)
                        stack.append((y,nr,P+(p,),A*F(y+1,y),h-i))
    print('small',e,count,mx)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    for e in (2,4):small(e)
    for ends,forced in [((),(37,61,73,79)),((13,),(121,127,157,199,241,313,397,499,997,1279))]:
        for x in forced:
            b=bound(6,(x,),ends)
            assert b<G
            print('ends',ends,'omit',x,'upper rounded up',(b*10**8).__ceil__(),'/ 100000000')
