"""Finite controls for the arithmetic in DivisorPacking.md."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod
from sympy import divisors, factorint, mobius, n_order, primerange, totient

rows = charges = losses = collisions = inversions = 0
shared = defaultdict(set)
for p in primerange(2, 20):
    radicals = {}
    for e in range(1, 37):
        factors = {int(r) for r in factorint(p**e+1) if r != 2}
        radicals[e] = prod(factors)
        orders = {r: int(n_order(p, r))//2 for r in factors}
        for r, s in orders.items():
            shared[r].add((p, s))
            assert e % s == 0 and (e//s) % 2
        d = e & -e
        t = e//d
        primitive = prod(r for r in factors if orders[r] == e)
        assert primitive == prod(Fraction(radicals[d*v])**int(mobius(t//v))
                                 for v in divisors(t))
        inversions += 1
        for D in divisors(e):
            b = (e//D) & -(e//D)
            u = e//(D*b)
            rows += 1
            for r, s in orders.items():
                w = D//gcd(D, s)
                assert (e//s) % w == 0 and pow(p, e//w, r) == r-1
                losses += w > 1
                first = s//gcd(s, D*b)
                assert u % first == 0
                total = Fraction()
                for v in divisors(u):
                    present = pow(p, D*b*v, r) == r-1
                    assert present == (v % first == 0)
                    if present:
                        total += Fraction(int(totient(u//v)), (u//v)*D*b*v)
                assert total == Fraction(1, D*b*first)
                charges += 1
for r, pairs in shared.items():
    for (p,s), (q,t) in combinations(sorted(pairs), 2):
        assert p != q
        g = gcd(s,t)
        L = isqrt(2*g)
        values = [p**(i*(s//g))*q**(j*(t//g))
                  for i in range(L+1) for j in range(L+1)]
        assert len(set(values)) == len(values) > 2*g
        assert len({x % r for x in values}) <= 2*g
        assert r**g <= (p**s*q**t)**L
        collisions += 1
print(dict(rows=rows, charges=charges, nontrivial_losses=losses,
           primitive_inversions=inversions, collisions=collisions))
