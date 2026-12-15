#!/usr/bin/env python3
"""Check finite arithmetic in the defect-four argument; not a proof of coverage."""

from fractions import Fraction
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def paths(p, excess, prefix=()):
    """Prime unary paths that spend exactly excess beyond the initial row."""
    path = prefix + (p,)
    if excess == 0:
        yield path
    for cost in range(1, excess + 2):
        parent = (1 << cost) * p - 1
        if prime(parent):
            yield from paths(parent, excess - cost + 1, path)


def main():
    arms3 = list(paths(3, 1))
    arms7 = list(paths(7, 0))
    assert {p[-1] for p in arms3} == {11, 19, 37, 73}
    assert {p[-1] for p in arms7} == {7, 13}
    assert not list(paths(7, 1))
    for left in arms3:
        for right in arms7:
            count = len(left) + len(right)
            assert left[-1] * right[-1] != (1 << (count + 3)) + 1

    # Fork candidates, enumerated by the location of the one extra cost.
    fork_candidates = []
    for left in paths(3, 0):
        for right in paths(7, 0):
            fork = 4 * left[-1] * right[-1] - 1
            if prime(fork):
                for trunk in paths(fork, 0):
                    fork_candidates.append((trunk[-1], len(left) + len(right) + len(trunk)))
            fork = 2 * left[-1] * right[-1] - 1
            if prime(fork):
                for trunk in paths(fork, 1):
                    fork_candidates.append((trunk[-1], len(left) + len(right) + len(trunk)))
    for left in arms3:
        for right in arms7:
            fork = 2 * left[-1] * right[-1] - 1
            if prime(fork):
                for trunk in paths(fork, 0):
                    fork_candidates.append((trunk[-1], len(left) + len(right) + len(trunk)))
    assert set(fork_candidates) == {(163, 4), (83, 3), (139, 4), (277, 5), (1021, 7)}
    for root, count in fork_candidates:
        assert root != (1 << (count + 3)) + 1

    # The D=7 survivor has three residual dyadic units, allowing two
    # cost-one rows after an even-exponent 7 row.
    assert Fraction(50, 49) * Fraction(18, 17) * Fraction(30, 29) < Fraction(8, 7)
    assert Fraction(12, 11) < Fraction(18, 17) * Fraction(30, 29)
    assert Fraction(28, 27) * Fraction(6, 5) * Fraction(8, 7) < Fraction(16, 9)
    assert Fraction(10, 9) * Fraction(6, 5) * Fraction(8, 7) * Fraction(12, 11) < Fraction(16, 9)
    print("Defect-four finite tables and rational comparisons verified.")
    print("Forest exhaustiveness and the general theorem require the written proof.")


if __name__ == "__main__":
    main()
