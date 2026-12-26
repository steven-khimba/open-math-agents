"""Finite algebra checks for CubicShield.md. No geometric claims tested."""
from sympy import Poly, cyclotomic_poly, divisors, factorint, symbols, totient
from functools import lru_cache

X = symbols('X')
@lru_cache(None)
def phi(d):
    return Poly(cyclotomic_poly(2*d, X), X)

pairs = tests = hits = 0
for G in range(1, 202, 2):
    p = max(factorint(G), default=1)
    for d in divisors(G):
        cube = phi(d)**3
        for h in divisors(G):
            pairs += 1
            if d > 1 and (3*totient(d)) % (2*h) == 0 and p > 3:
                assert (G//p) % h == 0
            rem = cube.rem(phi(h))
            for D in (1, 2, 3, 5, 7):
                tests += 1
                if (rem+D**3).is_zero:
                    hits += 1
                    assert p >= 5 and (G//p) % h == 0
assert hits > 0
print(pairs, 'index pairs,', tests, 'remainder checks,', hits, 'overlaps')
# All variables scaled by 20. Use minimum Q+C satisfying both requirements.
cases = 0
for x in range(21):
    t = 20-x
    for A in range(x+1):
        for F in range(41):
            for E in range(41):
                W2 = max(0, 4*A-2*t-2*E, 4*(x-4)-2*A-5*F)
                H2 = 2*(140+F+E-A-t)+W2
                assert 3*H2 >= 6*104 + 14*x
                cases += 1
print(cases, 'height comparisons passed')
