"""Small multigraph checks and actual physical cuts. No floating point."""
from itertools import product,combinations_with_replacement
from collections import Counter
from math import prod
from replay import factor,solve
if not __debug__:raise RuntimeError('Assertions required')
def graph(n):
    stats=Counter()
    opts=[list(c for d in (2,3) for c in combinations_with_replacement(
        [x for x in range(-1,n) if x!=i],d)) for i in range(n)]
    for cols in product(*opts):
        # R is a root-connected set. Enumerate them by adding one vertex.
        seen={0}
        todo=[0]
        worst=0
        while todo:
            mask=todo.pop()
            mult=[]
            for j,col in enumerate(cols):
                if mask>>j&1:continue
                b=sum(x==-1 or mask>>x&1 for x in col)
                if not b:continue
                mult.append(b)
                s=mask|1<<j
                if s not in seen:
                    seen.add(s);todo.append(s)
            ones=mult.count(1)
            lower=prod(mult)*3**(ones//2)*2**(ones%2)
            assert lower>=sum(mult)
            worst=max(worst,lower)
        if (1<<n)-1 not in seen:continue
        M=[[len(c) if i==j else -c.count(j) for j in range(n)] for i,c in enumerate(cols)]
        if n==1:det=M[0][0]
        elif n==2:det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
        else:
            # Integer elimination with positive principal pivots
            prev=1
            for k in range(n-1):
                for i in range(k+1,n):
                    for j in range(k+1,n):
                        M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
                prev=M[k][k]
            det=M[-1][-1]
        assert det>=worst,(cols,det,worst)
        stats['graphs']+=1
        stats['cuts']+=len(seen)
        stats['sharp']+=det==worst
    print(n,stats,flush=True)
def physical(n):
    f=factor(n)
    odds=sorted(set(f)-{2})
    a={p:factor(p**e+1) for p,e in f.items()}
    delta=solve([[(f[p] if p==q else 0)-a[p].get(q,0) for q in odds] for p in odds],[0]*len(odds))[0]
    for q in odds:
        R={2}
        while True:
            T=R|{x for p in R for x in a[p] if x!=q}
            if T==R:break
            R=T
        B=set(f)-R
        b=sum(a[x].get(q,0) for x in R)
        c=sum(a[x][2] for x in B)
        assert 1<=b<=delta and 2**c<2*q**b
        assert prod(x**f[x] for x in B)<=(4*c*q**b)**(2**c-1)
    print(n,delta,len(odds))
if __name__=='__main__':
    for n in (6,60,90,87360,146361946186458562560000):physical(n)
    for n in range(1,5):graph(n)
