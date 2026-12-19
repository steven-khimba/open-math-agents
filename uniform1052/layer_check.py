"""Exact raw cyclotomic checks on known and synthetic ledgers."""
from fractions import Fraction as F
from collections import Counter
from math import gcd, prod
from replay import factor

def layers(q,e):
    k=e&-e
    vals={}
    for b in range(1,e//k+1,2):
        if (e//k)%b: continue
        z=q**(k*b)+1
        den=prod(v for a,v in vals.items() if b%a==0)
        assert z%den==0
        vals[b]=z//den
        w=k*sum(gcd(i,b)==1 for i in range(1,b+1))
        yield b,w,vals[b]
    assert prod(vals.values())==q**e+1

def trace(q,N,cut):
    todo=[N]
    seen=Counter()
    A=F(1)
    c=j=0
    V=1
    while todo:
        fac=factor(todo.pop())
        c+=fac.pop(2,0)
        for p,a in fac.items():
            if p==q: j+=a
            elif p in cut: V*=p**a
            else:
                seen[p]+=a
                A*=F(p+1,p)**a
                todo.extend([p+1]*a)
    assert N*A==2**c*q**j*V
    return seen,A,c,j,V

def check(q,e,cut=None):
    if cut is None:
        raw=trace(q,q**e+1,set())[0]
        cut={p for p,a in raw.items() if a>1}
    full=trace(q,q**e+1,cut)
    rows=Counter()
    C=J=0
    P=1
    stats=Counter()
    for b,w,N in layers(q,e):
        seen,A,c,j,V=trace(q,N,cut)
        rows+=seen
        assert all(m==1 for m in rows.values())
        C+=c
        J+=j
        P*=V
        R=F(N,q**w)
        # exp(-1/(q-1)) <= R <= exp(1/(q-1)), using weaker rational bounds
        assert F(q-2,q-1)<=R<=F(q-1,q-2)
        assert R*A==F(2**c*V,q**(w-j)) if j<=w else R*A==2**c*V*q**(j-w)
        if R*A<2:
            assert j<w
            stats['below_two']+=1
        if R<1: stats['negative_log']+=1
        if j: stats['self_return']+=1
        if not V==1: stats['external']+=1
        stats['layers']+=1
    assert (rows,C,J,P)==(full[0],full[2],full[3],full[4])
    if (q,e)==(5,4) and cut=={5}:
        assert (C,J,P)==(7,1,1)
    return stats

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    for n in [6,60,90,87360,146361946186458562560000]:
        f=factor(n)
        assert prod(p**e+1 for p,e in f.items())==2*n
        cut={p for p,e in f.items() if p!=2 and e>1}
        for q in sorted(cut): print('actual',q,f[q],check(q,f[q],cut))
    total=Counter()
    for q in range(3,240,2):
        if factor(q)!={q:1}: continue
        for e in range(2,28):
            if q**e>10**12: break
            total.update(check(q,e))
            total['origins']+=1
    print('synthetic',total)
