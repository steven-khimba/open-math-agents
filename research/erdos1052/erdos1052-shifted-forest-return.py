#!/usr/bin/env python3
"""Replay the affine shift and lifted quotient on exact successor rows."""

from fractions import Fraction


def valuation(value, prime):
    assert value > 0
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def check_quotient(prime, exponent, retained, shift, returned, cost, leading, smallest):
    deficit = exponent - returned
    assert (prime**exponent + shift) % retained == 0
    gain = leading * prime**returned
    relative_error = 1 - Fraction(retained, gain)
    assert 0 < relative_error <= Fraction(cost, 2 * prime**smallest)
    collision = leading * shift + prime**deficit * (gain - retained)
    quotient, remainder = divmod(collision, retained)
    assert quotient > 0 and remainder == 0
    assert (quotient * retained - leading * shift) % prime**deficit == 0
    assert Fraction(quotient, 1) == Fraction(shift, prime**returned) + (
        prime**deficit + quotient
    ) * relative_error
    return quotient


def check_trunk(prime, exponent, path, returned, cost, leading, smallest):
    root, retained = path[0], path[-1]
    cofactor, remainder = divmod(prime**exponent + 1, root)
    assert remainder == 0
    multiplier = 1
    offset = 0
    for parent, child in zip(path, path[1:]):
        edge, remainder = divmod(parent + 1, child)
        assert remainder == 0 and edge % 2 == 0
        offset += multiplier
        multiplier *= edge

    assert root == multiplier * retained - offset
    ancestral = valuation(multiplier, prime)
    shift = 1 + cofactor * offset
    assert valuation(shift, prime) == ancestral < exponent - returned
    quotient = check_quotient(prime, exponent, retained, shift, returned, cost, leading, smallest)
    assert valuation(quotient, prime) == ancestral
    print(f"{prime}^{exponent}, path {path}: trunk valuation {ancestral}, "
          f"quotient valuation {valuation(quotient, prime)}")


if __name__ == "__main__":
    # Actual local p=7 layer with a returning root, then an exact simple path.
    check_trunk(7, 32, (7699649, 7333, 193, 97), 2, 1, 2, 2)

    # In Wall's solution, 313 supplies 157 and the retained 157 -> 79 path returns 5.
    check_trunk(5, 4, (313, 157), 1, 5, 32, 1)

    # Exact shifted divisibility with a small shift and a nontrivial quotient valuation.
    quotient = check_quotient(3, 9, 17, 3, 2, 1, 2, 2)
    assert valuation(quotient, 3) == 1
    assert 3**2 <= 2 * 3**(9 - 2 - 1)
