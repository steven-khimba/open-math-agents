"""Independent integer scan of successive powers, with direct leaf summation."""
from check_shared import cases,explore
from fractions import Fraction as F
from sympy import factorint
from functools import lru_cache

facts={x:factorint(x) for x in range(2,4099)}
def replay(q,low,skip,e):
    pool=[]
    for y in range(3,4097,2):
        if len(facts[y])!=1 or y in skip:continue
        p=next(iter(facts[y]))
        if p==q and (y==q or (e and y!=q**e)):continue
        f=facts[y+1]
        h=f.get(q,0)
        if 0<h<low or (q!=3 and 3 in f):continue
        pool.append((y,p,h,{r**v for r,v in f.items() if r not in (2,q)}))
    @lru_cache(None)
    def bound(H):
        d=1;s=F()
        while d*2<=H+1 or d<q**low:
            if d==1 or d>=q**low:
                x=d*2
                while x<=H+1:x*=2
                s+=F(8,x)
            d*=q
        return s+F(4,d)*(1+F(1,q-1))
    count=mx=0
    def visit(last,used,free,paid,A):
        nonlocal count,mx
        count+=1
        assert A<F(199,100)
        H=8
        while F(2*len(free),H)+bound(H)>=1-A*F(100,199):H*=2
        assert H<=4096
        mx=max(mx,H)
        for y,p,h,need in pool:
            if y>H:break
            if y<=last or p in used or not need<=free:continue
            if e and paid+h>e-1:continue
            visit(y,used|{p},(free-need)|({y} if p not in (3,q) else set()),paid+h,A*F(y+1,y))
    visit(1,set(),set(),0,F(1))
    return count,mx
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    assert [q for q,h,s,e in cases() if q>=7]==[x for x in range(7,109) if facts[x]=={x:1}]
    total=0
    for q,h,s,e in cases():
        result=replay(q,h,s,e)
        assert result==explore(q,h,s,exponent=e)
        total+=result[0]
    print('Independent scan matched prefix counts and maximum cutoffs for',total,'prefixes')
