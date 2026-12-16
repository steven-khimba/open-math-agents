#!/usr/bin/env python3
"""Exact checks for the Pell-core recurrence note."""

from __future__ import annotations

import math


def squarefree_part(n: int) -> int:
    out = 1
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent ^= 1
        if exponent:
            out *= p
        p += 1
    if n > 1:
        out *= n
    return out


def exact_once_kernel(n: int) -> int:
    out = 1
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent == 1:
            out *= p
        p += 1
    if n > 1:
        out *= n
    return out


def odd_p_values(t: int, max_index: int) -> dict[int, int]:
    """P_m(t)=sqrt(2)T_m(t/sqrt(2)) for positive odd m."""
    assert max_index % 2 == 1
    coefficient = 2 * (t * t - 1)
    values = {1: t}
    previous, current = t, 2 * t**3 - 3 * t
    values[3] = current
    for m in range(5, max_index + 1, 2):
        previous, current = current, coefficient * current - previous
        values[m] = current
    return values


def even_trace(t: int, exponent: int) -> int:
    """Return alpha^(2*exponent)+alpha^(-2*exponent)."""
    trace_one = 2 * (t * t - 1)
    if exponent == 0:
        return 2
    previous, current = 2, trace_one
    for _ in range(2, exponent + 1):
        previous, current = current, trace_one * current - previous
    return current


def check_seed(t: int, rows: int = 8) -> None:
    base = t * t - 2
    d = squarefree_part(base)
    kernel = exact_once_kernel(base)
    assert kernel % 2 == 1
    max_index = kernel * (2 * (rows + 1) + 1)
    values = odd_p_values(t, max_index)
    xs = [values[kernel * (2 * n + 1)] for n in range(rows + 2)]
    recurrence_coefficient = even_trace(t, kernel)

    for n in range(rows):
        assert xs[n + 2] == recurrence_coefficient * xs[n + 1] - xs[n]

    for x in xs:
        q = x * x - 2
        assert q % (d**3) == 0
        endpoint_a = math.isqrt(q // (d**3))
        assert endpoint_a * endpoint_a * d**3 == q
        if endpoint_a > 0:
            previous_same_core = (endpoint_a - 1) ** 2 * d**3
            assert previous_same_core <= (x - 2) ** 2

    print(
        f"t={t} D={d} T={kernel} C_digits={len(str(recurrence_coefficient))} "
        f"rows={rows}: recurrence and own-core checks PASS"
    )


def main() -> None:
    check_seed(3)
    check_seed(5)
    check_seed(7)


if __name__ == "__main__":
    main()
