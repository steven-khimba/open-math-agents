"""Finite algebra and injection checks for Half10. No asymptotic tests."""
from itertools import product
from sympy import Poly, cyclotomic_poly, divisors, symbols

if not __debug__:
    raise RuntimeError("Enable assertions")

x = symbols("x")
marks = 0
for d in range(1, 25):
    factors = [Poly(cyclotomic_poly(j, x), x) for j in divisors(4*d) if 2*d % j]
    for mask in range(1, 1 << len(factors)):
        f = Poly(1, x)
        for i, a in enumerate(factors):
            if mask >> i & 1:
                f *= a
        h = f.degree() // 2
        assert f.degree() == 2*h and f.all_coeffs() == f.all_coeffs()[::-1]
        assert Poly(x**(2*d)+1, x).rem(f).is_zero
        deriv = Poly(x, x)*f.diff() - h*f
        assert deriv.degree() == 2*h and deriv.is_sqf
        for c in (1, 2, 11, 100):
            shift = f*f + Poly(c*x**(2*h), x)
            assert shift.degree() == 4*h and shift.is_sqf
            assert shift.gcd(deriv).degree() == 0
            marks += 1
print(marks, "squarefree shifted Laurent numerators")
forests = branching = two_steps = 0
for n in range(1, 7):
    vertices = set(range(n))
    for parents in product(*(range(-1, v) for v in range(n))):
        kids = [{v for v in vertices if parents[v] == u} for u in vertices]
        for mask in range(1 << n):
            simple = {v for v in vertices if mask >> v & 1}
            marked = {v for v in vertices-simple if kids[v] & simple}
            rest = vertices-simple-marked
            used = {min(kids[v] & simple) for v in marked}
            assert len(used) == len(marked)
            failed = 0
            for v in rest:
                choices = kids[v] & marked
                branching += len(choices) > 1
                if not choices:
                    failed += 1
                    continue
                q = min(choices)
                r = min(kids[q] & simple)
                extra = (kids[q] & simple)-{r}
                if not extra:
                    extra = kids[r] & simple
                    two_steps += bool(extra)
                if extra:
                    assert extra.isdisjoint(used)
                    used.add(min(extra))
                else:
                    failed += 1
            assert len(used) == n-len(simple)-failed
            assert n <= 2*len(simple)+failed
            forests += 1
assert branching and two_steps
print(forests, "labelled forests,", branching, "branching choices,", two_steps, "second-step charges")
