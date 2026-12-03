#!/usr/bin/env python3
"""Exact local checks for the t=1 Aurifeuillean charge and e=11 reductions."""

from fractions import Fraction as Q
from functools import lru_cache
import json
from math import gcd, isqrt
from pathlib import Path

B = Q(6679429120, 5013362101)
DELTA = Q(1, 2**9) + Q(1, 2**19)
DELTA_PLUS = Q(1, 2**11) + Q(1, 2**23)
LOW = Q(5, 4) / (1 + DELTA_PLUS)
HIGH = Q(5, 4) / (1 - DELTA)
A_E11 = Q(6561, 4096)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def multiply(left, right):
    """Multiply coefficient pairs in Z[z]/(z²+1)."""
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c


def z_power(k):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]


def normalized_lane(numerator):
    return Q(numerator, 1 << (numerator.bit_length() - 1))


def replay_small_prime_collisions():
    cert_path = Path(__file__).with_name("q3-t1-small-prime-collisions.json")
    data = json.loads(cert_path.read_text())

    @lru_cache(maxsize=None)
    def pocklington(n):
        if n <= 100_000:
            assert prime(n), n
            return
        pieces = data["primes"][str(n)]
        assert len({p for p, _, _ in pieces}) == len(pieces)
        factored = 1
        for p, exponent, witness in pieces:
            assert 2 <= p < n and exponent > 0
            pocklington(p)
            assert pow(witness, n - 1, n) == 1
            assert gcd(pow(witness, (n - 1) // p, n) - 1, n) == 1
            factored *= p**exponent
        assert (n - 1) % factored == 0 and factored > isqrt(n)

    expected = {p for p in range(19, 129) if prime(p)}
    assert set(map(int, data["chains"])) == expected
    for p_text, chain in data["chains"].items():
        p = int(p_text)
        assert chain and all(q > 5 for q in chain)
        assert pow(4, p, 5) == 4
        assert pow(4, p, chain[-1]) == chain[-1] - 1
        for child, parent in zip([5, *chain], chain):
            pocklington(parent)
            assert (parent + 1) % child == 0
    assert len(expected) == 24


def main():
    collisions = {
        7: (29, 5),
        9: (109, 5),
        11: (397, 199, 5),
        13: (157, 79, 5),
        17: (26317, 13159, 5),
    }
    assert (4**5 + 1) % 25 == 0
    for n, chain in collisions.items():
        assert (4**n + 1) % 5 == 0 and (4**n + 1) % chain[0] == 0
        assert all(prime(p) for p in chain)
        assert all((p + 1) % child == 0 for p, child in zip(chain, chain[1:]))
    assert (4**3 + 1) % 13 == 0 and (13 + 1) % 7 == 0

    for residue in (1, 3, 5, 7):
        a, b = z_power(residue)
        sign = 1 if residue in (1, 7) else -1
        assert (a + 1, b) == multiply((sign, sign), z_power((residue - 1) // 2))
        lower_factor = 2**residue + 1 - 2**((residue + 1) // 2)
        upper_factor = 2**residue + 1 + 2**((residue + 1) // 2)
        assert (lower_factor % 5 != 0) == (residue in (1, 7))
        assert (upper_factor % 5 == 0) == (residue in (1, 7))
    assert (2**7 + 1 - 2**4) % 3 == 2

    assert Q(3, 2) / (1 + DELTA) > B * Q(28, 25)
    assert Q(3, 2) * (1 - DELTA) / (1 + DELTA) > B * Q(28, 25)
    assert Q(2) * (1 - DELTA) / (1 + DELTA) > B
    caps = (
        Q(45, 41),
        Q(8, 7) * Q(98, 96) * Q(256, 243) * Q(512, 507) * Q(12285, 12281),
        Q(16, 13) * Q(494, 492) * Q(512, 507) * Q(12285, 12281),
        Q(16, 13) * Q(104, 103) * Q(824, 822) * Q(12285, 12281),
    )
    assert all(cap < LOW for cap in caps)
    assert Q(16, 13) * Q(32, 31) > HIGH
    assert Q(16, 13) * Q(104, 103) * Q(128, 127) > HIGH
    assert all(not prime(p) for p in (25, 55, 205, 415))

    assert Q(45, 32) * Q(6, 5) / (1 + DELTA) > A_E11
    assert 1 + (2 * 3 + 2) > 8
    remaining_limit = A_E11 / Q(6, 5)
    pairs = [
        (divided, 7 - divided) for divided in range(3, 6)
        if normalized_lane(5 * 3**divided) / (1 + DELTA) <= remaining_limit
        and normalized_lane(3**(7 - divided)) / (1 + DELTA) <= remaining_limit
    ]
    assert pairs == [(3, 4), (5, 2)]
    x = Q(1, 2**65)
    assert (1 + x*x) / (1 - x - x*x/2) < 1 + 2*x
    assert (1 + x + x*x/2) / (1 - x*x) < 1 + 2*x
    for lane in (Q(81, 64), Q(9, 8)):
        assert lane * 2 * x < Q(1, 2**60)
    assert max(n for n in range(19, 129) if prime(n)) == 127
    assert 2 * 127**2 == 32258
    replay_small_prime_collisions()
    print("Checked 24 archived collision chains, Aurifeuillean arithmetic, and e=11 reduction.")


if __name__ == "__main__":
    main()
