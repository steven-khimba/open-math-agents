"""Exact threshold tests using integer powers for every logarithmic comparison."""
from fractions import Fraction as F
from math import lcm,prod
from pool_check import solve
from replay import factor

def test(n):
    f=factor(n)
    X={p:p**e for p,e in f.items()}
    a={p:factor(x+1) for p,x in X.items()}
    assert prod(x+1 for x in X.values())==2*n
    O=sorted(set(f)-{2})
    M=[[(f[p] if p==q else 0)-a[p].get(q,0) for q in O] for p in O]
    det,v=solve(M,[a[p][2] for p in O])
    z=dict(zip(O,v))
    H=lcm(*(x.denominator for x in v))
    sets=set()
    for i in range(1,1025):
        t=F(i,1024)
        scale=lcm(H,t.denominator)
        y={p:F(2**int(scale*z[p]),p**int(scale*(1+t))) for p in O}
        S=frozenset(p for p in O if y[p]>=1)
        if S in sets: continue
        sets.add(S)
        C=sum(a[p][2] for p in S)
        A=prod((F(X[p]+1,X[p]) for p in S),start=F(1))
        inc=prod(y[q]**a[p].get(q,0) for p in f if p not in S for q in S)
        out=prod(y[q]**a[p].get(q,0) for p in S for q in set(O)-S)
        assert inc>=1>=out
        assert inc/out==A**int(scale*(1+t))/2**int(scale*t*C)
        assert t*C<1+t
    print(n,len(sets),'sets including empty, H',H)
    return len(sets)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('total',sum(test(n) for n in [6,60,90,87360,146361946186458562560000]))
