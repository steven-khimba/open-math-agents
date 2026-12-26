#!/usr/bin/env python3
"""Finite checks for FiveGrowth.md; no primality package needed."""

from math import gcd, isqrt


def prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def vp(n: int, p: int) -> int:
    ans = 0
    while n % p == 0:
        n //= p
        ans += 1
    return ans


def prime_divisors(n: int):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        out.append(n)
    return out


def factor(n: int):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def check_repeated_ledger(D: int):
    fs = factor(D)
    es = {r: max(2, f) for r, f in fs.items()}
    rad = 1
    physical = 1
    E = 1
    H = 1
    for r, e in es.items():
        rad *= r
        physical *= r**e
        E *= e
        H = max(H, r**e)
    assert physical >= D
    assert physical >= rad**2
    assert rad**2 <= H ** len(fs)
    assert 2 ** len(fs) <= E


odd_cases = 0
for b in [p for p in range(3, 45) if prime(p)]:
    for e in range(2, 7):
        y = b**e
        for q in prime_divisors(y + 1):
            if q <= 3 or q + 1 >= y:
                continue
            k = (y + 1) // q
            if k % 2:
                continue
            t = vp(q + 1, 2)
            D = (q + 1) >> t
            check_repeated_ledger(D)
            f = vp(D, b)
            assert f < e
            assert gcd(y, k + 1) == b**f
            assert y + (k + 1) == k * (q + 1) == k * (2**t) * D
            assert y >= 2 * q - 1
            odd_cases += 1

seed_cases = 0
for a in range(10, 37):
    N = 2**a + 1
    for q in prime_divisors(N):
        if q < 67:
            continue
        k = N // q
        if k == 1:
            # The proof excludes this in the five-simple core; the local
            # arithmetic identity below concerns the proper-factor case.
            continue
        assert k % 2 == 1 and k >= 3
        t = vp(q + 1, 2)
        assert t == vp(k + 1, 2)
        c = (k + 1) >> t
        D = (q + 1) >> t
        check_repeated_ledger(D)
        assert 2 ** (a - t) + c == k * D
        assert gcd(2 ** (a - t), c) == 1
        assert 2**a >= 3 * q - 1
        seed_cases += 1

print(f"checked {odd_cases} odd-supplier cases")
print(f"checked {seed_cases} proper binary-supplier cases")
print("all exact identities passed")
