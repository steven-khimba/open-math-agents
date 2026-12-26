"""Finite forest identities and comparisons for LayerPayments.md."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from sympy import totient
from check_layer_fork import examples, v2
if not __debug__: raise RuntimeError("Enable assertions")
stats=Counter()

def test(X,par,group,paid,outs,phi,index,data,J,Q,b,c):
    split={q for q in X if q!=2 and sum(q in row for row in paid.values())>=2}
    def touches(q):
        return q in split or any(touches(r) for r in paid[q])
    touched={i for q,i in index.items() if touches(q)}
    spent=extra=1
    for d in phi:
        G={q for q in par if group[q]==d}
        roots=[q for q,i in index.items() if i==d]
        V=prod(outs[q] for q in G)*prod(paid[2][q] for q in roots if par.get(q)!=2)
        I=prod(X[q]//paid[par[q]][q] for q in G)
        assert gcd(extra,I)==1
        spent*=V
        extra*=I
        H=prod(paid[2][q] for q in roots)
        A=prod(F(X[q]+1,X[q]) for q in G)
        S=sum(v2(X[q]+1) for q in G)
        assert A==F(2**S*V,H*I)
        if d in touched:
            assert V*I>1
            stats['touched comparisons']+=1
        for q in G:
            if q not in par.values():
                assert V%((X[q]+1)>>v2(X[q]+1))==0
        stats['groups']+=1
    assert (spent,extra)==(Q,J)
    odd_abundance=prod(F(X[q]+1,X[q]) for q in par)
    S_total=sum(v2(X[q]+1) for q in par)
    assert odd_abundance==F(2**S_total*Q,(X[2]+1)*J)
    assert F(X[2]+1,X[2])*odd_abundance==F(2**S_total*Q,X[2]*J)>1
    stats['forests']+=1
examples(test)

# Orders of 2 modulo Fermat factors give arbitrarily sized offsets
# in the model. Enumerate rational ratios without logarithmic rounding.
for L in [1,3,5,17,257,65537,2**127+1,2**400+2**50+1]:
    small=set()
    M=125
    for V in range(1,M+1,2):
        for J in range(1,M+1,2):
            r=F(L*V,J)
            t=r.numerator.bit_length()-r.denominator.bit_length()
            r/=F(2)**t
            if r<1: r*=2
            assert 1<=r<2
            if r-1<F(1,8*M*M): small.add(r)
            stats['normalised ratios']+=1
    assert len(small)<=1
    stats['offsets with a collision']+=bool(small)
for b in range(1,16):
    lo=F(1,2**b)
    for u in range(1,128,2):
        zs=[z for z in range(1,80) if 1/(2*lo)<=2**z*u-1<=2**12/lo]
        assert len(zs)<=15
        stats['terminal windows']+=1
print(dict(stats))
