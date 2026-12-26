"""Finite exact controls for SmallSeedSquares.md."""
from math import gcd, isqrt

count = repeated = composite = 0
for M in range(4, 101, 4):
    seen = set()
    for u in range(1, 501):
        q = 1+M*u
        h = (q*q+1)//2
        for v in range(1, (isqrt(h)-1)//M+1):
            r = 1+M*v
            if h%r:
                continue
            s = h//r
            assert (s-1)%M == 0
            w = (s-1)//M
            k = u*u-2*v*w
            assert k and k*M == 2*(v+w-u)
            x, y = 2*u-k*M, 2*(v-w)
            assert x*x+y*y == 2*k*k*M*M+8*k > 0
            key = (k,x,y)
            assert key not in seen
            seen.add(key)
            assert 4*v == 2*u+k*M+y and 4*w == 2*u+k*M-y
            repeated += r == s
            composite += any(s%d == 0 for d in range(2, min(isqrt(s)+1,100)))
            count += 1
assert repeated and composite
print(count, 'splits including', repeated, 'equal factors and at least', composite, 'composite complements')
checks = 0
for d in range(0, 301):
    for e in range(0, min(300,3*d//2)+1):
        for s in range(301):
            square = max(0, s-100-d+e)
            if 2*square <= 300-s+e:
                assert 2*d >= 3*s-500
            if square <= 300-s+3*e:
                assert 6*d >= 3*s-600
            checks += 1
print(checks, 'normalised height comparisons')
