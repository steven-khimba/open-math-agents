"""Upper bounds for odd abundance with a limited supply of 3 and 5."""
from check_whole import F, base, prod, lru_cache, factors

H = 200000
assert __debug__

def val(x,p):
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v

def bound(f, forced=(), skip=None, I=6, cap=False):
    # With cap, f is exact. Otherwise f is a lower bound.
    J=f-2 if cap else 0
    omitted=skip if isinstance(skip,tuple) else (skip,)
    @lru_cache(None)
    def valid(x):
        p=base(x)
        return (x not in omitted and p and p not in (3,5,19,37,73)
                and (p not in forced or p==x))

    @lru_cache(None)
    def edges(x):
        return [y for y in range(2*x-1,H+1,2*x) if valid(y)
                and all(z>x and valid(z) for p,z in factors((y+1)//x)
                        if p not in (2,3,5))]

    @lru_cache(None)
    def score(x,i,j):
        high=1+F(2,H)
        for y in edges(x):
            if 1+F(2,y-1)<=high: break
            a=val(y+1,3)
            b=val(y+1,5) if cap else 0
            if a<=i and b<=j:
                high=max(high,score(y,i-a,j-b))
        return high*F(x+1,x)

    ans={(i,j):F(1) for i in range(I+1) for j in range(J+1)}
    tail=F(0)
    for a in range(I+1):
        d=3**a
        b=0
        while not cap or b<=J:
            k=2*d
            if k>H+1:
                tail+=F(10,k)
                break
            while k<=H+1:
                x=k-1
                k*=2
                if x==1 or not valid(x):continue
                tmp=ans.copy()
                cost=b if cap else 0
                for i,j in ans:
                    for u in range(a,i+1):
                        for v in range(cost,j+1):
                            tmp[i,j]=max(tmp[i,j],ans[i-u,j-v]*score(x,u-a,v-cost))
                ans=tmp
            tail+=F(8,k)
            d*=5
            b+=1
    assert 0<=tail<1
    return ans[I,J]*prod(F(x+1,x) for x in (729,73,37,19,5**f))/(1-tail)

S=F(1,100000)
loss=F(45,4)*S/(1-S)
def test(label,a,*args,**kwargs):
    upper=bound(*args,**kwargs)
    lower=2*(1-loss)/(1+F(1,2**a))
    print(label,'upper ppm', (upper*10**6).__ceil__(),'lower ppm',int(lower*10**6))
    assert upper<lower

if __name__=='__main__':
    test('omit 7',5,2,skip=7)
    for f in (2,3):
        test('f='+str(f),8,f,cap=True)
    test('omit 11',8,4,skip=11)
    test('omit 13',10,4,skip=13)
    simple=(7,11,13)
    test('f=4',11,4,simple,cap=True)
    test('omit 31',11,5,simple,skip=31)
    simple+=(31,)
    test('at most five copies of 3',16,5,simple,I=5)
    more=(17,23,29,43,61,79)
    for x in more:
        test('omit '+str(x),16,6,simple,skip=x)
    simple+=more
    for x in (67,103,127,157):
        test('omit '+str(x),16,6,simple,skip=x)

    simple+=(67,103,127,157)
    test('omit both 47 and 59',16,6,simple,skip=(47,59))
    for last in (47,59):
        rows=simple+(last,729,73,37,19)
        assert sum(val(x+1,3) for x in rows)==6
        assert sum(val(x+1,2) for x in rows)>=43
        assert {x for x in rows if x%3==2}=={11,17,23,29,last}
        assert {x for x in rows if x%3==2 and x%4==1}=={17,29}
    for q,parent in ((13,103),(17,67),(73,729)):
        assert (parent+1)%q==0
    for b,d,q in [(2,6,13),(2,4,17),(5,2,13),(5,8,17),(5,36,73)]:
        assert pow(b,d,q)==q-1
    assert (2**14+1)==5*29*113 and 2**10+1==25*41
    assert all(base(x)==x for x in (41,113))
