"""Simultaneous supplier bound for all target sets in known examples."""
from itertools import combinations
from math import prod
from replay import factor,solve

def check(n):
    f=factor(n)
    X={p:p**e for p,e in f.items()}
    a={p:factor(x+1) for p,x in X.items()}
    odds=sorted(set(f)-{2})
    M=[[(f[p] if p==q else 0)-a[p].get(q,0) for q in odds] for p in odds]
    det,_=solve(M,[0]*len(odds))
    def reach(T):
        R={2}
        while True:
            new=R|{q for p in R for q in a[p] if q not in T}
            if new==R: return R
            R=new
    assert reach(set())==set(f)
    cases=multi=0
    for k in range(1,len(f)):
        for ss in combinations(odds,k):
            T=set(ss)
            sup={q:{p for p in odds if q in a[p]} for q in T}
            if not all(sup.values()): continue
            cases+=1
            multi+=k>1
            bound=1
            while T:
                R=reach(T)
                b={q:sum(a[p].get(q,0) for p in R) for q in T}
                q=max(sorted(T),key=b.get)
                for r in T:
                    assert b[r]>=len(sup[r]&R)
                    assert 1+len(sup[r]-R)<=len(set(f)-R)
                assert 2**len(set(f)-R)<2*prod(r**i for r,i in b.items())
                assert b[q]>0
                bound*=b[q]
                T.remove(q)
            assert bound<=det
    print(n,'det',det,'target sets',cases,'multiple targets',multi)
    return cases,multi

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('total',*map(sum,zip(*(check(n) for n in [6,60,90,87360,146361946186458562560000]))))
