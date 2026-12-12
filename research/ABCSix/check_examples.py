#!/usr/bin/env python3
"""Small exact checks for the six-consequences paper.

This is deliberately dependency-free.  It checks the identities and finite
arithmetic examples used to motivate the paper; it is not a proof of any
asymptotic statement or a replacement for the accompanying Lean archives.
"""

from __future__ import annotations

from math import factorial, isqrt, prod


def polynomial_mul(left: list[int], right: list[int]) -> list[int]:
    """Multiply coefficient lists written in increasing degree order."""
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def polynomial_pow(value: list[int], exponent: int) -> list[int]:
    result = [1]
    for _ in range(exponent):
        result = polynomial_mul(result, value)
    return result


def polynomial_add(left: list[int], right: list[int]) -> list[int]:
    size = max(len(left), len(right))
    return [
        (left[i] if i < len(left) else 0)
        + (right[i] if i < len(right) else 0)
        for i in range(size)
    ]


def factorisation(value: int) -> dict[int, int]:
    assert value > 0
    factors: dict[int, int] = {}
    candidate = 2
    while candidate * candidate <= value:
        while value % candidate == 0:
            factors[candidate] = factors.get(candidate, 0) + 1
            value //= candidate
        candidate = 3 if candidate == 2 else candidate + 2
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


def powerful_part(value: int) -> int:
    return prod(p**e for p, e in factorisation(value).items() if e >= 2)


def radical(value: int) -> int:
    return prod(factorisation(value))


def valuation(value: int, prime: int) -> int:
    result = 0
    assert value > 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def primes_below(limit: int) -> list[int]:
    return [
        candidate
        for candidate in range(2, limit)
        if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1))
    ]


def check_five_term_identity() -> None:
    # X^2 (X^2 - 4)^3 + 27 = (X^2 - 1)^2 (X^4 - 10X^2 + 27).
    x_squared = [0, 0, 1]
    left = polynomial_add(
        polynomial_mul(x_squared, polynomial_pow([-4, 0, 1], 3)), [27]
    )
    right = polynomial_mul(
        polynomial_pow([-1, 0, 1], 2), [27, 0, -10, 0, 1]
    )
    assert left == right

    # Check the corresponding radical support on representative blocks.
    for centre in range(3, 80):
        block = prod(range(centre - 2, centre + 3))
        f_value = centre**2 * (centre**2 - 4) ** 3
        residual = centre**4 - 10 * centre**2 + 27
        assert f_value + 27 == (centre**2 - 1) ** 2 * residual
        assert radical(f_value * (f_value + 27)) <= radical(block) * abs(residual)


def correction(block_start: int, length: int) -> int:
    terms = range(block_start, block_start + length)
    result = 1
    for prime in primes_below(length):
        divisible = sum(term % prime == 0 for term in terms)
        exponent_one = sum(
            term % prime == 0 and term % (prime * prime) != 0 for term in terms
        )
        if divisible >= 2:
            result *= prime**exponent_one
    return result


def check_periodic_correction() -> None:
    for length in range(1, 9):
        period = prod(prime * prime for prime in primes_below(length))
        for start in range(1, 80):
            terms = list(range(start, start + length))
            whole = powerful_part(prod(terms))
            separate = prod(powerful_part(term) for term in terms)
            assert whole == separate * correction(start, length)
            assert correction(start, length) == correction(start + period, length)

    for start in range(1, 80):
        expected = 2 if start % 2 == 0 else 1
        assert correction(start, 3) == expected


def check_pell_examples() -> None:
    x, y = 3, 1
    for index in range(7):
        assert x * x - 8 * y * y == 1
        assert x % (3 ** (index + 1)) == 0
        if index >= 1:
            start = x - 1
            pell_divisor = start * (start + 2) * 3 ** (index + 1)
            assert start * (start + 2) == 8 * y * y
            assert pell_divisor % (8 * y * y) == 0

            # The first nontrivial block is still small enough for an exact
            # powerful-part calculation: 98, 99, 100.
            if index == 1:
                terms = [start, start + 1, start + 2]
                whole = powerful_part(prod(terms))
                separate = prod(powerful_part(term) for term in terms)
                assert whole % pell_divisor == 0
                assert whole == 88_200 and separate == 44_100
        x, y = x * (4 * x * x - 3), y * (4 * x * x - 1)


def check_factorial_width_example() -> None:
    # The paper's example 7! = 70 * 72 has width m = 2.
    n, factors = 7, [70, 72]
    width = factors[-1] - factors[0]
    maximum_two_adic = max(valuation(value, 2) for value in factors)
    assert prod(factors) == factorial(n)
    assert valuation(factorial(n), 2) <= len(factors) + maximum_two_adic + width // 2
    assert valuation(factorial(n), 2) <= maximum_two_adic + width
    assert (factorial(n) // factorial(width)) % factorial(n - width) == 0

    # Check the omitted-factor valuation inequality from the refinement.
    omitted = prod(set(range(factors[0], factors[-1] + 1)) - set(factors))
    for prime in primes_below(factors[-1] + 1):
        height_term = 0
        power = prime
        while power <= factors[-1]:
            height_term += 1
            power *= prime
        assert (
            valuation(omitted, prime) + valuation(factorial(n), prime)
            <= valuation(factorial(width), prime) + height_term
        )


def main() -> None:
    if not __debug__:
        raise SystemExit("Run without -O so that all arithmetic checks are active.")
    checks = [
        check_five_term_identity,
        check_periodic_correction,
        check_pell_examples,
        check_factorial_width_example,
    ]
    for check in checks:
        check()
        print(f"ok: {check.__name__}")
    print("all exact arithmetic checks passed")


if __name__ == "__main__":
    main()
