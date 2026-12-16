#!/usr/bin/env python3
"""Verify one consecutive-powerful 3-AP from the (3, 1, 2) conic.

Every positive powerful integer has a unique representation a^2 b^3 with b
squarefree.  Enumerating all squarefree b with b^3 at most the upper endpoint
therefore proves that the displayed interval contains no omitted powerful number.
"""

from math import isqrt


X = 16_856_942
D = 82_564
A = X * X - D
B = X * X
C = X * X + D


def cube_root_floor(value: int) -> int:
    lo, hi = 0, 1
    while hi**3 <= value:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**3 <= value:
            lo = mid
        else:
            hi = mid
    return lo


def squarefree_sieve(limit: int) -> bytearray:
    squarefree = bytearray(b"\x01") * (limit + 1)
    squarefree[0] = 0
    for prime_candidate in range(2, isqrt(limit) + 1):
        prime_square = prime_candidate * prime_candidate
        for multiple in range(prime_square, limit + 1, prime_square):
            squarefree[multiple] = 0
    return squarefree


def powerful_in_interval(lower: int, upper: int) -> list[tuple[int, int, int]]:
    kernel_limit = cube_root_floor(upper)
    squarefree = squarefree_sieve(kernel_limit)
    found: set[tuple[int, int, int]] = set()
    for kernel in range(1, kernel_limit + 1):
        if not squarefree[kernel]:
            continue
        kernel_cube = kernel**3
        coefficient = isqrt(lower // kernel_cube)
        for candidate in range(max(1, coefficient - 1), coefficient + 4):
            value = candidate * candidate * kernel_cube
            if lower <= value <= upper:
                found.add((value, kernel, candidate))
    return sorted(found)


def main() -> None:
    assert A + C == 2 * B
    assert A == 27 * 3_244_120**2
    assert B == X**2
    assert C == 8 * 5_959_829**2

    found = powerful_in_interval(A, C)
    expected = [
        (A, 3, 3_244_120),
        (B, 1, X),
        (C, 2, 5_959_829),
    ]
    assert found == expected, (found, expected)
    print(f"verified consecutive powerful AP: {A}, {B}, {C}; difference {D}")


if __name__ == "__main__":
    main()
