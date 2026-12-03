#!/usr/bin/env python3
"""Exact arithmetic and neutral-core census for the e=2 large-t argument."""

from fractions import Fraction
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def odd_factors(n):
    while n % 2 == 0:
        n //= 2
    divisor = 3
    while divisor <= isqrt(n):
        while n % divisor == 0:
            yield divisor
            n //= divisor
        divisor += 2
    if n > 1:
        yield n


def neutral_core(q):
    """Return the unique possible neutral q²+1 forest, or None."""
    vertices = set()
    pending = list(odd_factors(q * q + 1))
    while pending:
        p = pending.pop()
        if p == q or p in vertices:
            return None
        vertices.add(p)
        pending.extend(odd_factors(p + 1))
    return tuple(sorted(vertices))


def tail(first_vertex):
    return 1 + Fraction(2, first_vertex - 1)


def lane(q):
    return Fraction(q, 1 << (q.bit_length() - 1))


def main():
    assert all(prime(n) for n in (7, 13, 31, 61, 127, 487))
    assert all(not prime(n) for n in (25, 121, 253, 973, 1015, 2047))

    path7 = Fraction(8, 7) * max(tail(55), Fraction(14, 13) * tail(103))
    path31 = Fraction(32, 31) * max(
        tail(247),
        Fraction(62, 61) * max(tail(853), Fraction(488, 487) * tail(3895)),
    )
    path127 = Fraction(128, 127) * tail(1777)
    far = 1 / (1 - Fraction(8, 3 * 8190))
    assert (path7, path31, path127, far) == (
        Fraction(64, 51), Fraction(2048, 1947), Fraction(112, 111), Fraction(12285, 12281)
    )
    bound = path7 * path31 * path127 * far
    assert bound == Fraction(6679429120, 5013362101)
    assert bound * (1 + Fraction(1, 1322)) < Fraction(4, 3)

    candidates = [
        q for q in range(5, 1323)
        if prime(q) and Fraction(4, 3) < lane(q) <= bound * (1 + Fraction(1, q - 1))
    ]
    survivors = [(q, neutral_core(q)) for q in candidates if neutral_core(q) is not None]
    assert survivors == [(11, (31, 61))]
    assert bound / path31 * tail(43) == Fraction(10250240, 7724749) < Fraction(4, 3)
    print(f"Checked {len(candidates)} candidate primes; unique neutral core: {survivors}")
    print("The q=11 packet cap is 10250240/7724749 < 4/3.")


if __name__ == "__main__":
    main()
