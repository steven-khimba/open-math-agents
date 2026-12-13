"""Check the exact packing bounds on the five known examples."""
from math import prod
from sympy import factorint


def check(n):
    factors = factorint(n)
    a = factors.pop(2)
    s = 2**a + 1
    u, rem = divmod(n, 2**a * s)
    assert rem == 0
    Q = set(factorint(u))
    outside = set(factors) - Q
    r, k = len(outside), len(Q)
    succ = {p: p**e + 1 for p, e in factors.items()}
    assert prod(succ.values()) == 2**(a+1) * u
    t = {p: (x & -x).bit_length()-1 for p, x in succ.items()}
    d = {p: x >> t[p] for p, x in succ.items()}
    assert prod(d.values()) == u and sum(t.values()) == a+1
    assert prod(d[p] for p in outside) <= s
    assert sum(t[q] for q in Q) >= a+1-2*r
    for T in range(3, a+2):
        large = {q for q in Q if t[q] >= T}
        assert all(q % 8 == 7 and s % q for q in large)
        assert sum(any(d[p] % q == 0 for q in large) for p in outside) <= a//(T-1)
        for L in range(1, a+2):
            assert r <= a//(T-1) + 2*L**(k-len(large)) + a//L
    print(n, a, k, r, max((t[q] for q in Q), default=0))


if __name__ == '__main__':
    for n in (6, 60, 90, 87360, 146361946186458562560000):
        check(n)
