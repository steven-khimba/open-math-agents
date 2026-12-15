"""Exact controls for the adjacent-cut overlap lemma and its D-escape."""

from math import gcd

from sympy import isprime, primerange


def stress_transition(q, k):
    """A bounded-defect adjacent transition with overlap at least q."""
    assert isprime(q) and q >= 5 and k % 3 == 1
    s = t = 1
    d, f, B, W = 3, 1, 1, q
    D = 4 * k * q - 3
    F = q * (12 * k * q - 2 * k - 9)
    R = 6 * q - 1
    O = R * D
    X = 8 * k * q * q - 6 * q - 1
    G = F * W
    P = R * X

    assert X + 1 == 2**t * W * D
    assert G * B == F * W
    assert R == 2**t * W * d - B * f
    assert O == R * D == 2**s * F + d
    assert P == R * X // B == 2 ** (s + t) * G + f
    assert gcd(F, O) == gcd(G, P) == gcd(W, D) == 1
    assert gcd(W, F) >= q
    assert gcd(W, F) <= d + B * D * f
    return X, D, F, O, G, P


rows = []
for q in primerange(5, 100):
    for k in range(1, 10_000, 3):
        X = 8 * k * q * q - 6 * q - 1
        if isprime(X):
            data = stress_transition(q, k)
            rows.append((q, k, *data[:3]))
            break
    else:
        raise AssertionError(f"finite search found no prime row for q={q}")

assert rows[0] == (5, 4, 769, 77, 1115)
print("stress rows", len(rows))
print("first", rows[0])
print("last", rows[-1])
