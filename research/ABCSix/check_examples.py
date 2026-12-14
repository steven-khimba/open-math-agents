#!/usr/bin/env python3
"""Exact checks for Radicals, gaps and consecutive products and its companion note.

This is deliberately dependency-free.  It checks the identities and finite
arithmetic examples in the two papers. It is not a proof of any
asymptotic statement or a replacement for the accompanying Lean archives.
"""

from __future__ import annotations

from itertools import combinations
from math import comb, factorial, isqrt, prod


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
    # Equation (4) includes both the omitted product and h! with h = n - m.
    # Generate every increasing factorisation for n <= 9 with width m <= n.
    # For t factors, a_1^t <= n! <= a_t^t and a_t - a_1 <= n, so it
    # suffices to try a_1 within n of the integer t-th root.
    seen = set()
    for n in range(2, 10):
        target = factorial(n)
        for t in range(2, n + 2):
            lo, hi = 1, target + 1
            while lo + 1 < hi:
                mid = (lo + hi) // 2
                if mid**t <= target:
                    lo = mid
                else:
                    hi = mid
            for first in range(max(1, lo - n), lo + 1):
                for rest in combinations(range(first + 1, first + n + 1), t - 1):
                    if first * prod(rest) != target:
                        continue
                    last = rest[-1]
                    width = last - first
                    h = n - width
                    omitted = prod(set(range(first + 1, last)) - set(rest))
                    assert prod(range(first, last + 1)) == target * omitted
                    assert (target // factorial(width)) % factorial(h) == 0
                    for prime in primes_below(last + 1):
                        height, power = 0, prime
                        while power <= last:
                            height += 1
                            power *= prime
                        a = valuation(omitted, prime)
                        assert (
                            a + valuation(factorial(h), prime)
                            <= a + valuation(target, prime) - valuation(factorial(width), prime)
                            <= height
                        )
                    assert h // 2 <= valuation(factorial(h), 2) <= last.bit_length() - 1
                    seen.add((n, (first, *rest), omitted))
    # Nontrivial omissions and an empty set of omissions.
    assert (7, (70, 72), 71) in seen
    assert (7, (2, 3, 4, 5, 6, 7), 1) in seen


def check_two_critical_values() -> None:
    # The derivative in Lemma 5 and the images of a, b and c.
    for a, b, c in combinations(range(-5, 6), 3):
        g = polynomial_mul(polynomial_pow([-a, 1], b-a), polynomial_pow([-c, 1], c-b))
        derivative = [i * g[i] for i in range(1, len(g))]
        factored = polynomial_mul(
            polynomial_pow([-a, 1], b-a-1), polynomial_pow([-c, 1], c-b-1)
        )
        assert derivative == polynomial_mul(factored, [-b*(c-a), c-a])
        values = [sum(v * x**i for i, v in enumerate(g)) for x in (a, b, c)]
        assert values[0] == values[2] == 0 and values[1] != 0


def check_shared_primes() -> None:
    assert radical(prod(range(19, 23))) == radical(prod(range(54, 58))) == 2 * 3 * 5 * 7 * 11 * 19
    for k in range(1, 8):
        for length in range(1, 8):
            t = k + length - 1
            for gap in range(12):
                left = range(19, 19 + k)
                right = range(left.stop + gap, left.stop + gap + length)
                shared = factorisation(prod(left)).keys() & factorisation(prod(right)).keys()
                span = right[-1] - left[0]
                assert prod(range(span - t + 1, span + 1)) % prod(shared) == 0
                assert comb(span, t) % prod(p for p in shared if p > t) == 0


def check_orders() -> None:
    for n in range(2, 33):
        single = [p for p, e in factorisation(2**n - 1).items() if e == 1]
        orders = [next(a for a in range(1, n + 1) if pow(2, a, p) == 1) for p in single]
        for a in set(orders):
            assert n % a == 0
            assert orders.count(a) <= min(a, max(single) // a)


def main() -> None:
    if not __debug__:
        raise SystemExit("Run without -O so that all arithmetic checks are active.")
    checks = [
        check_two_critical_values,
        check_five_term_identity,
        check_periodic_correction,
        check_pell_examples,
        check_shared_primes,
        check_orders,
        check_factorial_width_example,
    ]
    for check in checks:
        check()
        print(f"ok: {check.__name__}")
    print("all exact arithmetic checks passed")


if __name__ == "__main__":
    main()
