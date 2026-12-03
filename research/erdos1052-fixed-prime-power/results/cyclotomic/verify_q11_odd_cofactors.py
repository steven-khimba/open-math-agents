#!/usr/bin/env python3
"""Replay exclusions for 11^(2m) when v2(a)=1 and a listed odd prime divides m."""

import json
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

DATA = Path(__file__).with_name("q11-odd-cofactor-certificates.json")


def verify(data):
    @lru_cache(maxsize=None)
    def prime(p):
        assert p >= 2
        cert = data["primes"].get(str(p))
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
            assert gcd(pow(witness, (p - 1) // r, p) - 1, p) == 1
        assert (p - 1) % factor == 0 and factor > isqrt(p)

    expected = {
        str(n) for n in range(3, 182, 2)
        if all(n % d for d in range(2, isqrt(n) + 1))
    }
    assert set(data["cases"]) == expected | {"197", "199", "211"}
    for cofactor, row in data["cases"].items():
        prime(int(cofactor))
        exponent = 2 * int(cofactor)
        assert len(row) == 1

        def verify_path(path):
            assert path and pow(11, exponent, path[0]) == path[0] - 1
            for p in path:
                assert p not in (2, 11)
                prime(p)
            for parent, child in zip(path, path[1:]):
                assert (parent + 1) % child == 0

        if "bad_divisor" in row:
            d = row["bad_divisor"]
            assert d % 6 == 5 and pow(11, exponent, d) == d - 1
        elif "cross" in row:
            path = row["cross"]
            verify_path(path)
            assert path[-1] % 3 == 2
            # 5 repeats the binary seed itself. All other such primes
            # repeat its demand for 3.
        else:
            left, right = row["collision"]
            verify_path(left)
            verify_path(right)
            p = left[-1]
            assert p == right[-1]
            lparent = left[-2] if len(left) > 1 else None
            rparent = right[-2] if len(right) > 1 else None
            if lparent == rparent:
                if lparent is None:
                    assert pow(11, exponent, p**2) == p**2 - 1
                else:
                    assert (lparent + 1) % p**2 == 0
    return len(data["cases"])


if __name__ == "__main__":
    count = verify(json.loads(DATA.read_text()))
    print(f"Verified the exclusions for {count} odd primes, including every odd prime through 181.")
