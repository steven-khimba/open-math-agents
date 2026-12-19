"""Small labelled checks of the exterior subset bound."""
from shapes import strong, Counter, product, combinations_with_replacement
from math import prod
def count(cols):
    result=0
    for parent in product(*cols):
        for i in range(len(cols)):
            p=i
            for _ in cols:
                if p==-1:break
                p=parent[p]
            if p!=-1:break
        else:result+=1
    return result
def check(n,cap):
    opts=[list(c for d in range(2,cap+1) for c in combinations_with_replacement(
        [x for x in range(-1,n) if x!=i],d)) for i in range(n)]
    stats=Counter()
    for cols in product(*opts):
        A=[i for i,c in enumerate(cols) if -1 in c]
        if not A or not strong(cols):continue
        K=[cols[i].count(-1) for i in A]
        delta=count(cols)
        stats['checked']+=1
        assert delta>=prod(k+1 for k in K)-1+int(n>len(A))*prod(K)
        assert delta>=2*sum(K)-1
        if delta!=4 or sum(K)<2:continue
        if len(A)==1:
            assert K==[2]
            stats['double root']+=1
        elif n==2:
            assert K==[1,1] and sorted(map(len,cols))==[2,3]
            stats['two vertices']+=1
        else:
            assert n==3 and K==[1,1]
            middle,=set(range(3))-set(A)
            assert all(cols[i]==(-1,middle) for i in A) and cols[middle]==tuple(A)
            stats['path']+=1
    print(n,cap,stats,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for n,cap in [(2,8),(3,4),(4,3)]:check(n,cap)
