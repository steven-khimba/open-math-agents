"""Exact cut tests and integer-weight versions of the determinant bound."""
import ast
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd,prod
from pathlib import Path

known=ast.literal_eval(next(x.value for x in ast.parse(
    Path(__file__).with_name('check_height.py').read_text()).body
    if isinstance(x,ast.Assign) and x.targets[0].id=='known'))
stats=Counter()

def test(X,tag):
    def part(x,q):
        a=1
        while x%q==0:
            a*=q
            x//=q
        return a
    G=sorted(X,key=X.get)
    pay={(p,q):part(X[p]+1,q) for p in G for q in G}
    internal=prod(pay.values())
    if any(X[q]%prod(pay[p,q] for p in G) for q in G):return
    J=prod(x+1 for x in X.values())//internal
    I=prod(X.values())//internal
    if J>=2*I:return
    assert 1<F(J,I)<2 and 2**len(G)<=J
    a={p:(X[p]+1)//prod(pay[p,q] for q in G) for p in G}
    kids={p:[q for q in G if pay[p,q]==X[q]] for p in G}
    Z={p:prod(pay[p,q] for q in G if q not in kids[p]) for p in G}
    for i in range(len(G)):
        low=G[:i]
        R=F(I,J)*prod(F(X[p]+1,X[p]) for p in low)
        assert 0<1-R<=F(len(G),X[G[i]]+1)
        assert R.numerator<=I*J*prod(Z[p] for p in low)
        kept=set()
        for p in low:
            assert all(q in low and X[q]<X[p] for q in kids[p])
            if Z[p]>1 or kept.intersection(kids[p]):kept.add(p)
        removed=set(low)-kept
        adjusted={p:a[p]*prod(X[q] for q in kids[p] if q in removed) for p in kept}
        assert prod(adjusted.values())<=J
        for p in kept:
            assert X[p]+1==adjusted[p]*Z[p]*prod(X[q] for q in kids[p] if q in kept)
        for base in set(Z[p] for p in kept)-{1}:
            for p in kept:
                power=1
                while power*base<=Z[p]:power*=base
                rat=F(Z[p],power)
                assert Z[p]==power*rat and power<=Z[p]<power*base
                stats['rational substitutions']+=1
                stats['nontrivial denominators']+=rat.denominator>1
        stats[tag]+=1
        stats['mixed rows']+=any(sum(1<pay[p,q]<X[q] for q in G)>=2 for p in low)

for e in known:
    rows=[p for p in e if p!=2]
    for k in range(1,len(rows)+1):
        for G in combinations(rows,k):
            test({p:p**e[p] for p in G},'known cuts')
# Partial groups with repeated recipient capacities and actual prime successors.
for a,b,c in product(range(8,13),repeat=3):
    test({3:3**a,5:5**b,7:7**c,11:11,13:13,29:29,41:41,59:59,89:89,179:179},'synthetic cuts')
# Weighted integer vectors test the determinant inequality, including exact rays.
vec=list(product(range(5),repeat=3))
for x,y in product(vec,repeat=2):
    s,t=sum(y),sum(x)
    if not s:continue
    D=sum(abs(x[i]*y[j]-x[j]*y[i]) for i,j in combinations(range(3),2))
    pos=[i for i in range(3) if s*x[i]>t*y[i]]
    minor=sum(s*x[i]-t*y[i] for i in pos)
    assert 2*minor>=D>=minor
    stats['positive grouped minors']+=minor>0
    E=sum(abs(x[i]-(t//s)*y[i]) for i in range(3))
    assert s*E<=2*D+s*s
    stats['vector pairs']+=1
    stats['parallel positive']+=D==0 and t>0
assert all(stats[k]>0 for k in ('mixed rows','nontrivial denominators','synthetic cuts','parallel positive'))
print(dict(stats))
