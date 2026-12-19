"""Enumerate labelled compressed components with 2 or 3 rooted choices.
Finite check only. Incoming counts capped at three and size at four."""
from itertools import product,combinations_with_replacement
from collections import Counter

def trees(cols):
    result=[]
    for parent in product(*cols):
        for i in range(len(cols)):
            p=i
            for _ in cols:
                if p==-1: break
                p=parent[p]
            if p!=-1: break
        else: result.append(parent)
        if len(result)>3: break
    return result

def strong(cols):
    for i in range(len(cols)):
        R={i}
        for _ in cols:
            R|={p for x in R for p in cols[x] if p!=-1}
        if len(R)!=len(cols): return False
    return True

def check(n):
    opts=[list(c for d in [2,3] for c in combinations_with_replacement(
        [x for x in range(-1,n) if x!=i],d)) for i in range(n)]
    cnt=Counter()
    for cols in product(*opts):
        ext=sum(c.count(-1) for c in cols)
        if not 1<=ext<=3 or not strong(cols): continue
        T=trees(cols)
        if len(T) not in [2,3]: continue
        delta=len(T)
        if n==1:
            assert ext==delta
            shape='singleton'
        elif ext>=2:
            assert delta==3 and cols==((-1,1),(-1,0))
            shape='two entries'
        elif len(set(T))>1:
            assert len(set(T))==delta==3
            fork,=[t for t in T if sum(i not in t for i in range(n))==2]
            x,y=[i for i in range(n) if i not in fork]
            assert fork[x]==fork[y]
            assert set(cols[x])=={fork[x],y} and len(cols[x])==2
            assert set(cols[y])=={fork[y],x} and len(cols[y])==2
            tail={x,y}
            v=fork[x]
            while v!=-1:
                assert cols[v].count(fork[v])==1
                assert set(cols[v]) <= tail|{fork[v]}
                tail.add(v)
                v=fork[v]
            assert len(tail)==n
            shape='fork'
        else:
            assert len(set(T))==1
            path=[-1]
            for _ in cols:
                assert T[0].count(path[-1])==1
                path.append(T[0].index(path[-1]))
            assert cols[path[-1]]==(path[-2],)*delta
            for i in range(1,n):
                c=cols[path[i]]
                assert c.count(path[i-1])==1
                assert all(x==path[i-1] or x in path[i+1:] for x in c)
            shape='chain'
        cnt[delta,shape]+=1
    print(n,dict(cnt))
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    for n in range(1,5): check(n)
