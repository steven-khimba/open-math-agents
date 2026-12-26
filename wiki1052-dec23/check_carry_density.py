"""Exact controls for CarryDensity.md. Run with assertions enabled."""
from fractions import Fraction as F
from math import isqrt, prod
from collections import Counter
from random import Random

stats = Counter()


def check(heads, marks, n, target, C):
    h, P = len(heads), prod(heads)
    J, D = target.as_integer_ratio()
    M = 1 + sum(map(len, marks))
    terms = [(0, 1, ())]
    for i, (a, path) in enumerate(zip(heads, marks)):
        terms = [(v, c*a, missing+(i,)) for v,c,missing in terms] + [
            (v+s, -c, missing) for v,c,missing in terms for s in path]
    assert len(terms) <= M**h
    coeff = Counter()
    for v, c, _ in terms:
        coeff[v] += c
    def prefix(b):
        return [a-sum((F(1,1<<s) for s in path if s<=b), F())
                for a,path in zip(heads,marks)]
    delta = prod(prefix(n))-target
    assert 0 < delta*(1<<n) <= C
    assert sum(F(c,1<<v) for v,c in coeff.items()) == target+delta
    R = J-D*P
    nz = set()
    for k in range(n):
        if k:
            R = 2*R-D*coeff[k]
        if R:
            nz.add(k)
    if D & (D-1):
        assert len(nz)==n
        stats['non-dyadic'] += 1
    else:
        stats['dyadic'] += 1
    assert len(nz) <= (2*D*C).bit_length()+len(terms)*(2+(2*D*P).bit_length())
    for i,path in enumerate(marks):
        if path and prefix(n)[i]*(1<<max(path)) > J:
            d = (target/prefix(n)[i]).denominator
            assert d & (d-1)
            stats['forced odd denominator'] += 1
    cuts = {v: missing for v,c,missing in terms if missing and v<n}
    charged = set()
    for s,e in zip(sorted(cuts), sorted(cuts)[1:]+[n]):
        L = e-s
        B = L//(2*h)
        bs = [max([0]+[v for v in marks[i] if v<=B]) for i in cuts[s]]
        if not min(bs) or 2**L <= (P*M**h+C)**2:
            continue
        r = s+sum(bs)
        assert coeff[r]*(-1)**h > 0
        block = set(range(s,r))
        assert block <= nz and block.isdisjoint(charged)
        charged.update(block)
        ys = prefix(B)
        for i,b in zip(cuts[s],bs):
            w = ys[i]*(1<<b)
            assert w.denominator == 1 and w.numerator%2
            d = (target/ys[i]).denominator
            if w > J:
                assert d & (d-1)
                stats['forced odd denominator'] += 1
            assert 0 < (prod(ys)-target)/ys[i]*(1<<B) <= C+h*P
    stats['charged indices'] += len(charged)
    stats['zero carries'] += n-len(nz)


def radical(square, n):
    def ceiling(k):
        return isqrt((square.numerator << (2*k))//square.denominator)+1
    return ceiling(0), [k for k in range(1,n+1) if 2*ceiling(k-1)-ceiling(k) == 1]


for target in [F(16),F(31,3),F(53,4)]:
    heads,marks = zip(radical(F(6),256),radical(target**2/6,256))
    check(heads,marks,256,target,2*prod(heads))
rng = Random(1052)
for h in range(1,6):
    for _ in range(40):
        n = 512
        heads = [rng.randrange(2,10) for i in range(h)]
        marks = [sorted({1,3,7, rng.randrange(100,300),rng.randrange(350,n)})
                 for i in range(h)]
        value = prod(a-sum(F(1,1<<s) for s in path) for a,path in zip(heads,marks))
        check(heads,marks,n,value-F(1,rng.choice([1,3])<<n),1)
# A fixed first factor and a periodic second expansion.
# The other path supplies the digits of a repeating rational until that change.
for n in [256,512,1024]:
    # Use 3 - 1/4 = 11/4, second 24/11, so node 11 > 6.
    path = [k for k in range(1,n+1) if ((9<<k)//11)%2]
    check([3,3],[[2],path],n,F(6),18)
assert all(stats[k] for k in ['charged indices','forced odd denominator','zero carries'])
for key in sorted(stats):
    print(key,stats[key])
