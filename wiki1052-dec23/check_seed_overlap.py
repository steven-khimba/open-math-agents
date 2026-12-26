"""Finite controls for SeedOverlap. Run with Python and SymPy."""
from math import gcd
from sympy import Poly, cyclotomic_poly, divisors, symbols

X = symbols("X")
factor_tests = phase_tests = balance_tests = 0
for a in range(4, 49, 4):
    for m in range(1, 21):
        g = gcd(a, m)
        while g % 2 == 0:
            g //= 2
        value = 2 ** (a // g) * X ** (m // g)
        product = Poly(1, X)
        for d in divisors(g):
            term = Poly(cyclotomic_poly(2*d, X), X).compose(Poly(value, X))
            assert term.is_irreducible
            product *= term
            factor_tests += 1
        assert product == Poly(1 + 2**a * X**m, X)
for g in range(1, 52, 2):
    modulus = Poly(X**g+1, X)
    for d in divisors(g):
        f = Poly(cyclotomic_poly(2*d, X), X)
        for b in range(2, 14, 2):
            remainder = (f**b).rem(modulus)
            for D in range(1, 6):
                assert modulus.gcd(remainder+D**b).degree() == 0
                phase_tests += 1
assert (Poly(cyclotomic_poly(10, X), X)**3+1).rem(Poly(cyclotomic_poly(6, X), X)).is_zero
for x in range(101):
    for z in range(x+1):
        for N in range(201):
            assert 2*N+x+z+2*max(0, 2*(x-z)-N) == 5*x-3*z+2*max(0,N-2*(x-z))
            balance_tests += 1
print(f"{factor_tests} irreducible factors, {phase_tests} coprimality checks, one odd exception, {balance_tests} balance identities")
top = 0
for G in range(1, 100, 2):
    modulus = Poly(cyclotomic_poly(2*G, X), X)
    for d in divisors(G):
        remainder = (Poly(cyclotomic_poly(2*d, X), X)**3).rem(modulus)
        for D in range(1, 5):
            assert modulus.gcd(remainder+D**3).degree() == 0
            top += 1
for A in range(51):
    for outside in range(2*A, 101):
        for F in range(51):
            assert 2*A+5*F+2*outside <= 6*(F+outside-A)
print(f"{top} cubic top-factor checks and final cost inequality passed")
