"""Finite checks for the two and three factor cases. Enable assertions."""

from sympy import factorint, primerange, isprime, n_order
from itertools import combinations
from math import gcd
from check_six_smooth import run
from check_three_small_power import check_even_powers


def supports(s):
    out = [run(s + (r,)) for r in mersenne]
    print(s, sum(t[0] for t in out), max(t[1] for t in out), flush=True)
    return max(t[1] for t in out)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mersenne = tuple(2**j - 1 for j in range(3, 53) if isprime(2**j - 1))
    # Three factors: supplement the existing SixSmooth ledger.
    for pr in (
        (641, 6700417),
        (319489, 974849),
        (114689, 26017793),
        (114689, 63766529),
        (26017793, 63766529),
    ):
        assert supports(pr) <= 222400523
    supports((114689, 26017793, 63766529))
    # Two factors: exclude indices through 4096 or record all small factors.
    for b, u, v in [
        (512, 2424833, 7455602825647884208337395736200454918783366342657),
        (1024, 45592577, 6487031809),
        (2048, 319489, 974849),
        (4096, 114689, 26017793),
    ]:
        w, rem = divmod(2**b + 1, u * v)
        assert not rem and gcd(u, v) == gcd(u * v, w) == 1 and min(u, v, w) > 1
    assert 641 * 6700417 == 2**32 + 1 and 274177 * 67280421310721 == 2**64 + 1
    assert all(isprime(q) for q in (641, 6700417, 274177, 67280421310721))
    # PARI checks 128,256, where all factors exceed the bound.
    pairs = [(32, 641), (32, 6700417), (64, 274177)]
    for line in open("smooth_divisors.log"):
        b, p = map(int, line.split())
        assert isprime(p) and pow(2, b, p) == p - 1
        pairs.append((b, p))
    assert len(pairs) == 13
    check_even_powers()
    for b, p in pairs:
        assert (p - 1) % 128 == 0 and p > 512
        q = next(
            q for q in [11, 13] if n_order(p, q) % 5 == 0 or n_order(p, q) % 3 == 0
        )
        assert n_order(2, q) == q - 1
        # X=p^e below the fixed head threshold. Test both a head and a
        # single prime power predecessor. Composite odd parts eliminate both
        # when they need at least two extra recipients.
        e = 2
        while p**e < 2**52:
            support = sorted(factorint((p**e + 1) // 2))
            if (p, e) == (641, 2):
                assert support == [205441]
            elif 3 not in support:
                outside = [
                    d for d in support if pow(2, b, d) != d - 1 and d not in mersenne
                ]
                assert len(outside) >= 2, (p, e, support)
            print("small", p, e, support)
            e += 1
        # Large X. The first marked vertex with a proper prime factor of
        # valuation one suffices, provided the earlier vertices exceed 2^52.
        tests = []
        for j in range(1, 7):
            x = p ** (1 << j)
            if x < 2**52:
                continue
            for k in range(1, 8):
                assert (x - 1) % 2 ** (k + 1) == 0
                assert (x - 1) // 2 ** (k - 1) + 1 > 2**52
                v = 1 + (x - 1) // 2**k
                r = next(
                    (
                        r
                        for r in primerange(3, 3000)
                        if v > r and v % r == 0 and v % (r * r) != 0
                    ),
                    None,
                )
                if r:
                    tests.append((j, k, r))
                    break
            else:
                raise AssertionError((p, j))
        print("large", p, q, tests)
    assert isprime(205441) and 641**2 + 1 == 2 * 205441
    assert (205441 + 1) // 2 == 139 * 739 and isprime(139) and isprime(739)
    supports((641, 6700417, 205441))
