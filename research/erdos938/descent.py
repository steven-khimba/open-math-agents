"""Check the descent on every successful rational rescaling."""
import csv
from collections import Counter
from math import gcd, prod
from rays import deficient, root

with (root/'rays.csv').open() as f:
    rows = [tuple(map(int, row)) for row in list(csv.reader(f))[1:]]
scales = {(u,v,g):s for a,b,c,d,s,u,v,g in rows}
assert len(scales) == len(rows)
targets = Counter()
for u,v in sorted({k[:2] for k in scales}):
    assert gcd(u,v) == 1
    primes = {p for n in (u-v,u,u+v) for p in deficient(n)}
    T = prod(primes)
    for (i,j,g),s in scales.items():
        if (i,j)!=(u,v):continue
        S = prod(p for p in primes if g%p**3==0 and g%p**4!=0)
        h = T*T*S
        assert g%h==0 and not set(deficient(g//h))
        assert (u,v,h) in scales
        targets[u,v,h,scales[u,v,h],s]+=1
print('u v reduced_scale reduced_squares original_squares count')
for k,n in sorted(targets.items()):print(*k,n)
print('distinct reduced triples',len({k[:3] for k in targets}))
