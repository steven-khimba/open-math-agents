#!/usr/bin/env python3
"""Exhibit prime transfers surviving any selected finite two-arm depth.

The selected cell follows the terminal pair (7, 31) and makes no further
mark through absolute binary depth H.  An unbounded later jump is therefore
still represented by the cell used in experiment 6.  All interval operations
are exact.  SymPy is used only to locate a candidate prime.  The printed GP
commands allow independent proof-grade primality checks.
"""

from fractions import Fraction

from sympy import nextprime


def target_interval(depth: int) -> tuple[Fraction, Fraction]:
    """Return the open odd-branch transfer-mantissa interval for the cell."""
    if depth < 5:
        raise ValueError("depth must be at least 5")
    x = 7 << (depth - 3)
    y = 31 << (depth - 5)
    scale = Fraction(4, 3)
    lower = scale * Fraction(1 << (2 * depth), x * y)
    upper = scale * Fraction(1 << (2 * depth), (x - 1) * (y - 1))
    assert 1 < lower < upper < 2
    return lower, upper


def first_prime_at_scale(lower: Fraction, upper: Fraction, exponent: int) -> int | None:
    two = 1 << exponent
    start = (lower.numerator * two + lower.denominator - 1) // lower.denominator
    q = int(nextprime(start - 1))
    if q * upper.denominator >= upper.numerator * two:
        return None
    assert q * lower.denominator > lower.numerator * two
    assert q.bit_length() - 1 == exponent
    return q


def main() -> None:
    for depth in (16, 24, 32, 48, 64):
        lower, upper = target_interval(depth)
        exponent = 2 * depth
        while True:
            q = first_prime_at_scale(lower, upper, exponent)
            if q is not None:
                break
            exponent += 1
        print(
            f"depth={depth} scale={exponent} q={q} "
            f"width={float(upper-lower):.6e} "
            f"gp='isprime({q})'"
        )


if __name__ == "__main__":
    main()
