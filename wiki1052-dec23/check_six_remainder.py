"""Upper bounds with all suppliers of 3 fixed. Assumes only 3 and 5 may split."""
from check_whole import F, base, prod, lru_cache, factors

P=(7,11,13,31,17,23,29,43,61,79,67,103,127,157,19,37,73)
H=30000000
assert __debug__

def bound(last,skip=(),stop=()):
    fixed=P+(last,)
    free=set(fixed)
    for x in fixed+(729,):
        for p,y in factors(x+1):
            if p>5:
                free.remove(y)

    @lru_cache(None)
    def valid(x):
        if x%3!=1 or x in skip:return False
        p=base(x)
        return p and p not in fixed+(3,5)

    @lru_cache(None)
    def score(x):
        if x in stop:return F(x+1,x)
        high=1+F(2,H)
        for y in range(2*x-1,H+1,2*x):
            if 1+F(2,y-1)<=high:break
            if not valid(y):continue
            if all(z>x and (valid(z) or z in free)
                   for p,z in factors((y+1)//x) if p not in (2,5)):
                high=max(high,score(y))
        return high*F(x+1,x)

    ans=prod(F(x+1,x) for x in fixed+(729,5**12))
    for x in free:
        ans*=score(x)*F(x,x+1)
    tail=F(0)
    d=1
    while 2*d<=H+1:
        k=2*d
        while k<=H+1:
            if k>2 and valid(k-1):ans*=score(k-1)
            k*=2
        tail+=F(8,k)
        d*=5
    tail+=F(5,d)
    assert 0<tail<1
    return ans/(1-tail)

def test(last,skip=(),stop=()):
    upper=bound(last,skip,stop)
    print(last,'omit',skip,'stop',stop,'upper rounded up', (upper*10**9).__ceil__(),'/ 1000000000')
    assert upper<2/(1+F(1,2**42))

if __name__=='__main__':
    for last in (47,59):test(last,skip=(199,))
    test(59,stop=(313,))
    test(59,stop=(29,))
    for x in (229,313,397,457,463,487,499,823,859,997,1249,1279,1999):
        test(59,skip=(x,))
    assert 5**4+1==2*313 and 2**14+1==5*29*113
    assert 5**16+1==2*2593*29423041
    assert all(base(x)==x for x in (2593,1297,29423041))
    assert 2593+1==2*1297 and (1297+1)%11==(29423041+1)%11==0
