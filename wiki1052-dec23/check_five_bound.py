from fractions import Fraction as F
from functools import lru_cache


def T(a):
    return F(65 * 2**a, 64 * (2**a + 1))


def check(a, q, X):
    """Check the exact algebra in the non-binary supplier case."""
    assert a >= 10 and q % 2 == X % 2 == 1
    assert (X + 1) % (2 * q) == 0
    p = T(a) * F(q, q + 1) * F(X, X + 1)
    gap = T(a) - p
    assert gap == T(a) * F(q + X + 1, (q + 1) * (X + 1))
    assert gap <= F(3, 2) * T(a) / (q + 1)


def ceil_fraction(z):
    return (z.numerator + z.denominator - 1) // z.denominator


@lru_cache(None)
def recursive_gap(m, t):
    """Explicit lower bound for the one-sided m-factor gap."""
    assert t > 1
    if m == 0:
        return t - 1
    previous = recursive_gap(m - 1, t)
    answer = previous / 2
    cutoff = ceil_fraction(2 * t / previous)
    for x in range(121, cutoff + 1, 2):
        new_target = t * F(x, x + 1)
        if new_target <= 1:
            continue
        candidate = F(x + 1, x) * recursive_gap(m - 1, new_target)
        answer = min(answer, candidate)
    return answer


for a in range(10, 40):
    assert T(a) > 1
    # The least possible odd supplier row, and several larger multiples.
    for q in (67, 73, 101, 1009):
        for k in (1, 2, 20):
            check(a, q, 2 * k * q - 1)

g = recursive_gap(2, T(10))
assert 0 < g <= T(10) - 1
assert ceil_fraction(F(3, 2) * T(10) / g) - 1 == 56888

print("fixed-a fifth-prime escape inequality verified")
