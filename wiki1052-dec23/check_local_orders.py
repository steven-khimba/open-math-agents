"""Finite controls for LocalSeedOrders. No tests of Vojta or asymptotic cutoffs."""
from fractions import Fraction as F
from math import gcd, prod
from sympy import divisors, factorint, n_order, totient, cyclotomic_poly

cases = pairs = 0
for c in range(1, 2000, 2):
    ds = divisors(c)
    weights = {d: F(int(totient(d)), c) for d in ds}
    assert sum(weights.values()) == 1
    for p, v in factorint(c).items():
        for j in range(1, v+1):
            assert sum(weights[d] for d in ds if (c//d)%p**j == 0) == F(1,p**j)
    for L in (3, 5, 11, 23):
        ps = [p for p in factorint(c) if p>L]
        y = prod((F(p-1,p) for p in ps), start=F(1))
        rest = [d for d in ds if any((c//d)%p==0 for p in ps)]
        assert sum(weights[d] for d in rest) == 1-y
        moment = sum(weights[d] * F(int(totient(d)),d) for d in rest)
        assert moment <= y*(1-y)+sum(F(1,p*p) for p in ps)
        cases += 1
for a in range(4, 161, 4):
    Y = 2**a+1
    primes = factorint(Y)
    orders = {r: int(n_order(2,r))//2 for r in primes}
    for r, n in orders.items():
        assert a%n == 0 and (a//n)%2 == 1
        assert int(cyclotomic_poly(2*n, 2)) % r == 0
        for m in orders.values():
            assert a*gcd(m,n) >= m*n
            pairs += 1
print(cases, 'probability and moment checks,', pairs, 'order pairs')
