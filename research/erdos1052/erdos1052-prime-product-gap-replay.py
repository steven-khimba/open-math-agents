"""Finite exact-arithmetic regression for the unrestricted product gap.

This checks small examples only; the general result is proved in the note.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import prod


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31,
          37, 41, 43, 47, 53, 59, 61, 67, 71)


def main():
    checked = 0
    large_next = 0
    for n in range(1, 6):
        lower = Fraction(1, 2 * (8 * n) ** (2**n))
        for primes in combinations(PRIMES, n):
            abundance = prod((Fraction(p + 1, p) for p in primes), start=Fraction(1))
            if abundance >= 2:
                continue
            assert 2 - abundance >= lower
            prefix = Fraction(1)
            for p in primes:
                if p > 8 * n * prefix.denominator:
                    large_next += 1
                    assert 2 - abundance > Fraction(1, 2 * prefix.denominator)
                    break
                prefix *= Fraction(p + 1, p)
            checked += 1
    print(f"Verified {checked} finite prime products; {large_next} used the large-next-prime case")
    general_checked = 0
    for n in range(1, 6):
        lower = Fraction(1, 2 * (8 * n) ** (2**n))
        for values in combinations_with_replacement(range(2, 15), n):
            abundance = prod((Fraction(x + 1, x) for x in values), start=Fraction(1))
            if abundance < 2:
                assert 2 - abundance >= lower
                general_checked += 1
    print(f"Verified {general_checked} finite integer products, including repeats and composites")


if __name__ == "__main__":
    main()
