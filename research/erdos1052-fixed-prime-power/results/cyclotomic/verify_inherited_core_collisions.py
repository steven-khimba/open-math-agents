#!/usr/bin/env python3
"""Replay ordinary-prime supplier collisions for q^(2^s*l)+1."""

import json
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

DATA = Path(__file__).with_name("inherited-core-collisions.json")


def verify(row):
    q, s = row["q"], row["s"]

    @lru_cache(maxsize=None)
    def prime(p):
        assert p >= 2
        cert = row["primes"].get(str(p))
        if cert is None:
            assert p < 20_000_000 and all(p % n for n in range(2, isqrt(p) + 1)), p
            return
        assert len({r for r, _, _ in cert}) == len(cert)
        factor = 1
        for r, exponent, witness in cert:
            assert 2 <= r < p and exponent > 0
            prime(r)
            factor *= r**exponent
            assert pow(witness, p - 1, p) == 1
            assert gcd(pow(witness, (p - 1)//r, p)-1, p) == 1
        assert (p - 1) % factor == 0 and factor > isqrt(p)

    prime(q)
    for ell, (left, right) in row["collisions"].items():
        ell = int(ell)
        prime(ell)
        assert ell % 2 == 1
        exponent = 2**s * ell
        for path in (left, right):
            for p in path:
                assert p not in (2, q)
                prime(p)
            assert pow(q, exponent, path[0]) == path[0]-1
            for parent, child in zip(path, path[1:]):
                assert (parent + 1) % child == 0
        target = left[-1]
        assert target == right[-1]
        # None denotes a direct core factor, not an ordinary shift.
        left_parent = left[-2] if len(left) > 1 else None
        right_parent = right[-2] if len(right) > 1 else None
        if left_parent == right_parent:
            if left_parent is None:
                assert pow(q, exponent, target**2) == target**2-1
            else:
                assert (left_parent + 1) % target**2 == 0
    return len(row["collisions"])


def main():
    rows = json.loads(DATA.read_text())
    total = 0
    for row in rows:
        count = verify(row)
        total += count
        print(f"q={row['q']}, v2(e)={row['s']}: {count} odd divisors excluded")
    print(f"{total} inherited collision certificates checked.")


if __name__ == "__main__":
    main()
