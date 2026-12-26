"""Finite exact comparisons used in PolynomialSeedMass.md."""
from fractions import Fraction as Q
from sympy import factorint

def w(y, c):
    return min(1, Q(2*c, y))

checks = 0
for c in range(1, 21):
    for y in range(1, 401):
        rate = w(y, c)
        assert 2*w(2*y, c)-rate >= (y <= c)
        assert 3*rate >= 2*rate + (y <= c)
        for coeff, factor in ((Q(3,2),1), (Q(3,4),2)):
            assert coeff*rate <= min(Q(3,2), Q(3*c, factor*y))
        checks += 1
for e in range(4, 5001):
    assert 4*e <= 15*(e-2-Q(e*(e%2),3))
for n in (6,60,90,87360,146361946186458562560000):
    f = factorint(n)
    a = f.pop(2)
    Y = 2**a+1
    seeds = set(factorint(Y))
    B = {p for p in f if p%4==3 and p not in seeds}
    assert seeds <= set(f)
    rows = {p:p**e+1 for p,e in f.items()}
    for p,r in rows.items():
        if p not in B:
            assert r%8
        if f[p]%2==0:
            assert all(r%b for b in B)
    assert sum((r&-r).bit_length()-1 for r in rows.values())==a+1
    for q in seeds:
        v = ((q+1)&-(q+1)).bit_length()-1
        assert v <= 2
        assert ((q+1)>>v)*(q*q-q+1) == (q**3+1)>>v
    for p in B:
        assert sum(factorint(r).get(p,0) for r in rows.values()) == f[p]
    print('a',a,'seeds',sorted(seeds),'B',sorted(B))
print(checks, 'weight cases and 4997 exponent checks passed')
