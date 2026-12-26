"""Dyadic cost versus abundance when the binary group supplies all of 3."""

from math import isqrt
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

SCALE = 10**18
N = 1024
CASES = (
    ((7,), ()),
    ((13,), ()),
    ((19,), (7,)),
    ((37,), (7,)),
    ((), (7, 19)),
)


def options(p, omit, occupied):
    # For every exponent >= 2 the square dominates in abundance and cost.
    yield 1, p * p
    if (
        p % 3 == 1
        and p not in omit
        and (p in (13, 37) or all((p + 1) % q for q in occupied))
    ):
        yield ((p + 1) & -(p + 1)).bit_length() - 1, p


def small_primes():
    for p in range(7, 100001, 2):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p


def upper(n, omit, occupied):
    dp = [SCALE] * (n + 1)
    singles = 0
    for p in small_primes():
        opts = list(options(p, omit, occupied))
        # Descending capacity prevents reusing a base.
        for i in range(n, 0, -1):
            best = dp[i]
            for t, x in opts:
                if i >= t:
                    val = dp[i - t]
                    best = max(best, val + (val + x - 1) // x)
            dp[i] = best
        if (1, p) in opts:
            singles += 1
            if singles == n:
                assert all(a <= b for a, b in zip(dp, dp[1:]))
                return dp, p
    raise RuntimeError("Increase prime limit")


def controls():
    # Exhaust tiny instances exactly, replacing unused capacity by nothing.
    from fractions import Fraction as F

    primes = list(small_primes())
    for omit, occupied in CASES:
        dp, p = upper(2, omit, occupied)
        opts = [
            [(0, 1)] + [(t, F(x + 1, x)) for t, x in options(q, omit, occupied)]
            for q in primes
            if q <= p
        ]
        # At most two bases can be used.
        vals = [F(1)] * 3
        for i, a in enumerate(opts):
            for b in opts[i + 1 :]:
                for (t, x), (s, y) in product(a, b):
                    for k in range(t + s, 3):
                        vals[k] = max(vals[k], x * y)
        for k, r in enumerate(vals):
            assert 0 <= dp[k] - r * SCALE <= 3


if __name__ == "__main__":
    controls()
    rows = []
    for omit, occupied in CASES:
        d, p = upper(N, omit, occupied)
        print(
            "omit",
            omit,
            "occupied",
            occupied,
            "last prime",
            p,
            "upper at capacity",
            N,
            d[-1],
            flush=True,
        )
        rows.append(d)
    m = list(map(max, zip(*rows)))
    print("scale", SCALE)
    for v in (3, 5, 10, 20, 45, 100, 200, 400, 800, 1024):
        print(
            "v", v, "without 5", m[v], "general", max(m[v], (26 * m[v - 1] + 24) // 25)
        )
    removed = []
    for j in range(1, N + 1):
        D = 5**j
        v = D.bit_length()
        if v > N:
            break
        Y = 5 ** (j + j % 2)
        if m[v - 1] * (Y + 1) * D < (SCALE * Y << v):
            removed.append(j)
    print("last j tested", j - 1, "excluded", len(removed))
    print(*removed)
