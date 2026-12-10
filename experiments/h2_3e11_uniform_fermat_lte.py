"""Replay examples for the all-phase Fermat-seed LTE obstruction at 3^11."""

from functools import cache
from math import gcd, prod

from sympy import factorint


# One certified prime divisor of F_t = 2^(2^t)+1 in six consecutive
# positive phases.  A solution would make every such divisor simple.
PHASE_ROOTS = {
    1: 5,
    2: 17,
    3: 257,
    4: 65537,
    5: 641,
    6: 274177,
}


@cache
def lucas_prime(n):
    if n == 2:
        return True
    if n < 2 or n % 2 == 0:
        return False
    factors = {int(p): e for p, e in factorint(n - 1).items()}
    if prod(p**e for p, e in factors.items()) != n - 1:
        return False
    if not all(lucas_prime(p) for p in factors):
        return False
    for witness in range(2, 1000):
        if pow(witness, n - 1, n) != 1:
            continue
        if all(
            gcd(pow(witness, (n - 1) // p, n) - 1, n) == 1
            for p in factors
        ):
            return True
    return False


def modular_valuation_of_two_power_plus(exponent, prime, cap):
    value = 0
    modulus = prime
    while value < cap and (pow(2, exponent, modulus) + 1) % modulus == 0:
        value += 1
        modulus *= prime
    return value


def integer_valuation(n, prime):
    value = 0
    while n % prime == 0:
        value += 1
        n //= prime
    return value


def verify():
    # The fixed 3^11 closure returns exactly three copies of 3.
    assert 3**11 + 1 == 4 * 67 * 661
    assert 67 + 1 == 4 * 17
    assert 17 + 1 == 2 * 3**2
    assert 661 + 1 == 2 * 331
    assert 331 + 1 == 4 * 83
    assert 83 + 1 == 4 * 3 * 7
    fixed_return = 3

    # Positive-phase examples check both the base valuation and two lifted
    # multipliers.  They illustrate v_q(2^(2^t u)+1)=v_q(F_t)+v_q(u).
    for phase, root in PHASE_ROOTS.items():
        assert lucas_prime(root)
        base_exponent = 1 << phase
        assert modular_valuation_of_two_power_plus(base_exponent, root, 3) == 1
        for power in (1, 2):
            multiplier = root**power
            assert multiplier % 2 == 1
            assert modular_valuation_of_two_power_plus(
                base_exponent * multiplier, root, power + 2
            ) == 1 + power

    # At phase zero, the repeated seed column is 3.  The core has already
    # used three of its eleven slots, so v_3(a) may be at most seven.
    for odd_part in (1, 5, 7, 11):
        for power in range(0, 9):
            a = odd_part * 3**power
            assert a % 2 == 1
            seed_valuation = integer_valuation(2**a + 1, 3)
            assert seed_valuation == 1 + integer_valuation(a, 3)
            assert (seed_valuation + fixed_return <= 11) == (power <= 7)

    print("Verified the fixed three-copy return from the 3^11 core.")
    print("Verified LTE lifts in phases 1 through 6 with recursive Lucas prime certificates.")
    print("Odd phase: every a divisible by 3^8 is excluded.")
    print("Positive phase t: a candidate requires F_t squarefree and gcd(F_t, a/2^t)=1.")


if __name__ == "__main__":
    verify()
