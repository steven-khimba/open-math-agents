"""Finite controls for GeneralPayment.md. Run with assertions enabled."""
from fractions import Fraction
from itertools import product
from math import prod
from sympy import divisors, factorint, primerange, totient

if not __debug__:
    raise RuntimeError("Enable assertions")


def odd_factors(p, e):
    values = {}
    for d in divisors(e):
        v = (p**d + 1) // prod(x for r, x in values.items() if d % r == 0)
        if d > 1:
            assert v % 2 and v >= (p - 1)**int(totient(d))
        values[d] = v
    assert prod(values.values()) == p**e + 1
    values[1] //= values[1] & -values[1]
    return values


tests = 0
for p in primerange(3, 250):
    for e in range(1, 202, 2):
        tests += len(odd_factors(p, e)) - 1
print("noninitial factors", tests)

for n in (6, 60, 90, 87360, 146361946186458562560000):
    exps = factorint(n)
    a = exps.pop(2)
    seeds = set(factorint(2**a + 1))
    other = sorted(set(exps) - seeds)
    F, b, t = {}, {}, {}
    for p, e in exps.items():
        z = p**e + 1
        t[p] = (z & -z).bit_length() - 1
        b[p] = (p + 1) >> t[p]
        assert b[p] << t[p] == p + 1
        parts = odd_factors(p, e) if e % 2 else {0: z // 2}
        F.update({(p, d): f for d, f in parts.items()})
    A = prod(Fraction(p**e + 1, p**e) for p, e in exps.items())
    c = sum(t[p] for p in seeds)
    choices = [[v for v in F if F[v] % q == 0] for q in other]
    count = 0
    for assignment in product(*choices):
        count += 1
        C = F.copy()
        for v, q in zip(assignment, other):
            assert C[v] % q == 0
            C[v] = C[v] // q * b[q]
        for (p, d), value in C.items():
            J = [q for v, q in zip(assignment, other) if v == (p, d)]
            if d == 0:
                assert all(q % 4 == 1 for q in J)
                assert value << (1 + len(J)) >= p**exps[p]
            elif J:
                assert value >= prod(b[q] for q in J)
            elif d == 1:
                assert value == b[p]
        assert n * A * 2**c == 2**(3*a + 2) * prod(C.values()) * prod(
            Fraction(q, q + 1) for q in other)
    assert count > 0
    print(n, "assignments", count)
