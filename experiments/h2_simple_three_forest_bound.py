"""Exact abundance bounds when 3 is simple and the repeated base is 1 mod 3."""
from fractions import Fraction
from functools import cache
from math import prod

from h2_repeated_exponent_phases import odd_primes


CUTOFF = 8192
MINIMUM_ABUNDANCE = Fraction(512, 257)  # a >= 8


def main():
    primes = odd_primes(CUTOFF)
    eligible = set()
    for p in primes:
        if p % 3 != 1:
            continue
        odd_part = (p + 1) // ((p + 1) & -(p + 1))
        if all(odd_part % q != 0 for q in primes if q % 3 != 1):
            eligible.add(p)

    @cache
    def path_bound(q):
        first_unchecked = 2 * q * ((CUTOFF + 1) // (2 * q) + 1) - 1
        tail = Fraction(first_unchecked + 1, first_unchecked - 1)
        for p in range(2*q - 1, CUTOFF + 1, 2*q):
            if p in eligible and (p + 1) % (q*q):
                tail = max(tail, path_bound(p))
        return Fraction(q + 1, q) * tail

    pure_paths = {
        p: path_bound(p) for p in eligible if (p & (p + 1)) == 0
    }
    pure = prod(pure_paths.values()) / (1 - Fraction(2, 8191))

    def charged_sum(z):
        power = z
        total = Fraction(0)
        geometric_factor = Fraction(4*z, 3*(z - 1))
        while 2*power - 1 <= CUTOFF:
            k = 1
            q = 2*power - 1
            while q <= CUTOFF:
                if q in eligible:
                    total += Fraction(2, q - 1)
                k += 2
                q = (1 << k) * power - 1
            total += geometric_factor * Fraction(2, (1 << k) * power)
            power *= z
        return total + geometric_factor * Fraction(z, (z - 1) * power)

    def beyond_three(z, pure_bound):
        charged_tail = Fraction(4*z, 3*(z - 1)**2)
        return pure_bound / (1 - charged_tail) * (1 + Fraction(1, z**3))

    assert Fraction(4, 3) * beyond_three(31, pure) < MINIMUM_ABUNDANCE
    assert Fraction(4, 3) * Fraction(18, 17) * beyond_three(31, pure) < MINIMUM_ABUNDANCE
    pure_without_path_seven = pure / path_bound(7)
    assert Fraction(8, 5) * beyond_three(
        61, pure_without_path_seven * Fraction(8, 7),
    ) < MINIMUM_ABUNDANCE

    # If 13 is not the supplier of 7, no eligible prime below 181 is.
    assert [
        p for p in range(13, 181, 14)
        if p in eligible and (p + 1) % 49
    ] == [13]
    alternate_path_seven = Fraction(8, 7) * Fraction(182, 180)
    assert Fraction(8, 5) * beyond_three(
        103, pure_without_path_seven * alternate_path_seven,
    ) < MINIMUM_ABUNDANCE

    # When 3, 5, 7 and 13 are simple, no further simple prime can be <=63.
    small_core = Fraction(8, 5) * Fraction(8, 7) * Fraction(14, 13)
    assert small_core * Fraction(64, 63) > 2
    assert small_core * Fraction(104, 103) * Fraction(128, 127) > 2
    assert 61 + 1 == 2 * 31
    assert 103 + 1 == 8 * 13 and 823 + 1 == 8 * 103
    assert 487 + 1 == 8 * 61 and 991 + 1 == 32 * 31
    assert all((z + 1) % 7 == 0 for z in (223, 433, 853))

    without_31 = pure / pure_paths[31]
    without_31_or_127 = without_31 / pure_paths[127]
    terminal_seven = Fraction(8, 7)
    chain_through_13 = terminal_seven * Fraction(14, 13)
    profiles = {
        61: pure_without_path_seven * alternate_path_seven
            / pure_paths[31] * Fraction(32, 31),
        103: without_31 / pure_paths[7] * chain_through_13,
        127: without_31_or_127,
        823: without_31_or_127 / pure_paths[7] * chain_through_13 * Fraction(104, 103),
    }
    for z, profile in profiles.items():
        ceiling = (
            Fraction(8, 5) * profile * (1 + Fraction(1, z**3))
            / (1 - charged_sum(z))
        )
        assert ceiling < Fraction(2048, 1025)  # a >= 10

    print("For z >= 31: a >= 8 forces v2(a) = 1.")
    print("For z >= 61: a >= 8 forces a simple supplier of 7.")
    print("For z >= 103: a >= 8 forces 13 to supply 7.")
    print("For a >= 10, only 3, 5, 7, 13 and 31 survive the odd-exponent H2 screen.")


if __name__ == "__main__":
    main()
