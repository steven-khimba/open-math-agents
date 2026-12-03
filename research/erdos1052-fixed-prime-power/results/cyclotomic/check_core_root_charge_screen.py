#!/usr/bin/env python3
"""Exact necessary-condition screen for the q-charge of a core seed root."""

from fractions import Fraction
from math import isqrt


def q_power(q, exponent):
    return Fraction(q**max(exponent, 0), q**max(-exponent, 0))


def integer_root(value, degree):
    lower, upper = 0, 1 << ((value.bit_length() + degree - 1) // degree)
    while lower < upper:
        middle = (lower + upper + 1) // 2
        if middle**degree <= value:
            lower = middle
        else:
            upper = middle - 1
    return lower


def first_in_class(residue, modulus):
    return residue if residue else modulus


def largest_in_class(bound, residue, modulus):
    return bound - (bound - residue) % modulus


def congruence_for_k(q, e, j, T):
    """The root and complement give K*T^2 = 5 modulo 2**(s+2)."""
    height = (e & -e).bit_length() - 1
    if q % 4 != 1 or height == 0:
        return 1, 2
    modulus = 1 << (height + 2)
    return 5 * pow(T * T, -1, modulus) % modulus, modulus


def pair_possible(T, X, K):
    total = K * T
    discriminant = total * total - 4 * (T * X + K)
    if discriminant < 0:
        return False
    root = isqrt(discriminant)
    if root * root != discriminant or (total - root) % 2:
        return False
    first, second = (total - root) // 2, (total + root) // 2
    A, B = (first, second) if first % 2 == 0 else (second, first)
    return A >= 2 and B >= 3 and B % 2 == 1


def large_k_branch(q, a, b, T, X, first, last, residue, modulus):
    # This branch needs K^3 >= (L^2+K^3)/2 >= X/2.
    lower = max(first, integer_root((X + 1) // 2, 3))
    if 2 * lower**3 < X:
        lower += 1
    lower += (residue - lower) % modulus
    if lower > last:
        return False
    Y = q**b
    upper_L = (4 * X * X + last * lower * lower) // (T * lower * lower)
    lower_M = max(1, Y - 2 * upper_L)
    # This branch needs K^3 >= (L^2+K^3)/2 = M*X/2.
    sharper_lower = integer_root((X * lower_M + 1) // 2, 3)
    if 2 * sharper_lower**3 < X * lower_M:
        sharper_lower += 1
    lower = max(lower, sharper_lower)
    lower += (residue - lower) % modulus
    if lower > last:
        return False
    upper_L = (4 * X * X + last * lower * lower) // (T * lower * lower)
    upper_M = (upper_L * upper_L + last**3) // X
    upper_N = (2 * upper_L + upper_M) // Y
    if upper_N == 0:
        return False
    # q^a divides N^3-L^7, and N^3=L^7 has no solution in this branch.
    return max(upper_N**3, upper_L**7) >= q**a


def large_l_branch(q, a, b, first, last, residue, modulus):
    # Here K^4 <= 50 q^(a-b). Bounds on K are tightened by each spacing test.
    bound = 50 * q_power(q, a - b)
    last = min(last, integer_root(bound.numerator // bound.denominator, 4))
    last = largest_in_class(last, residue, modulus)
    if first > last:
        return False
    coefficients = (1, 2, 5, 14, 42)
    for n in range(2, 6):
        for power in range(min(n - 1, 2) + 1):
            required = q_power(q, -max(0, (n - 1) * b - a))
            inverse_terms = Fraction(8450) * q_power(q, a - n * b) / first**(2 + 2 * power)
            for i in range(n - power, n):
                inverse_terms += (
                    coefficients[i] * q_power(q, a - i * b)
                    / first**(2 * power - 2 * n + 2 * i + 2)
                )
            if inverse_terms >= required:
                continue
            exponent = 2 * n + 1 - 2 * power
            needed = (required - inverse_terms) / (2 * q_power(q, -a - 2 * b))
            if last**exponent < needed:
                return False
            floor_needed = needed.numerator // needed.denominator
            lower = integer_root(floor_needed, exponent)
            if lower**exponent < needed:
                lower += 1
            first = max(first, lower + (residue - lower) % modulus)
            if first > last:
                return False
    return True


def allowed_charge(q, e, j, scan_limit=10_000):
    """False certifies impossibility; True only means this screen permits j."""
    if q < 7 or q % 2 == 0 or e < 1 or not 1 <= j <= e:
        raise ValueError("expected an odd q >= 7 and 1 <= j <= e")
    if 3 * j >= e:
        return False
    if 4 * j <= e:
        return True
    r = e - 3 * j
    a, b = 2 * r - j, j - r
    if a < 0:
        return False
    T, X = q**j, q**r
    first_bound = (T * X + 4) // (2 * T - 1)
    last = min(first_bound, isqrt(4 * X * X // (T - first_bound)))
    residue, modulus = congruence_for_k(q, e, j, T)
    first = first_in_class(residue, modulus)
    last = largest_in_class(last, residue, modulus)
    if first > last:
        return False
    if (last - first) // modulus + 1 <= scan_limit:
        return any(pair_possible(T, X, K) for K in range(first, last + 1, modulus))
    return (
        large_k_branch(q, a, b, T, X, first, last, residue, modulus)
        or large_l_branch(q, a, b, first, last, residue, modulus)
    )


def main():
    for q, e in ((17, 512), (17, 1024)):
        near_frontier = [j for j in range(e // 4 + 1, e + 1) if allowed_charge(q, e, j)]
        print(f"q={q}, e={e}: upper surviving charges {near_frontier}")
        print(f"q={q}, e={e}: largest R1 charge left by screen "
              f"{max(j for j in near_frontier if j % 2 == 0)}")
    # Exhaustively check known prime divisors in a small range, independently of the screen.
    primes = []
    for p in range(3, 3000, 2):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            primes.append(p)
    checked = 0
    for q in (7, 11, 17, 41, 53, 257):
        for e in range(2, 61):
            for p in primes:
                if pow(q, e, p) != p - 1 or (p + 1) % q:
                    continue
                j, value = 0, p + 1
                while value % q == 0:
                    j += 1
                    value //= q
                assert allowed_charge(q, e, j), (q, e, p, j)
                checked += 1
    print(f"checked against {checked} small charged prime divisors")


if __name__ == "__main__":
    main()
