from pool_check import solve
from replay import factor
from math import prod
def check(n):
    f=factor(n)
    X={p:p**e for p,e in f.items()}
    assert prod(x+1 for x in X.values())==2*n
    a={p:factor(x+1) for p,x in X.items()}
    O=sorted(set(f)-{2})
    def reach(i):
        S={i}
        while True:
            R=S|{p for j in S for p in a[j] if p!=2}
            if R==S: return R
            S=R
    def det(S):
        M=[[(f[p] if p==q else 0)-a[p].get(q,0) for q in S] for p in S]
        return solve(M,[0]*len(S))[0]
    groups={tuple(j for j in O if j in reach(i) and i in reach(j)) for i in O}
    assert prod(det(S) for S in groups)==det(O)
    for S in groups:
        if det(S)==1:
            assert len(S)==1 and f[S[0]]==1 or [X[p] for p in S]==[9,5]
    print(n,len(groups),'components',[(S,det(S)) for S in groups if any(f[p]>1 for p in S)])
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    assert {2**i%11 for i in range(1,11)}==set(range(1,11))
    for s,x in [(3,25),(5,121),(7,253)]:
        assert x in [1+2**i*(2**s-2) for i in range(1,s)] and factor(x)!={x:1}
    poly=[1,0,0,0,0,-1,0,0,0,0,1]
    for j in range(10,1,-1):
        poly[j-1]+=poly[j]
        poly[j-2]-=poly[j]
    assert poly[:2]==[0,0]
    for n in [6,60,90,87360,146361946186458562560000]: check(n)
