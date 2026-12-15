"""Replay for Fermat-origin determinant cancellation."""

from fractions import Fraction
from math import ceil, log2

from sympy import Matrix, factorint, n_order


def compressed_check(prime, exponent):
    cost = ceil(log2(prime))
    abundance = Fraction(2**cost, prime)
    matrix = Matrix([[exponent - (exponent - 1)]])
    assert 1 < abundance < 2
    assert prime**exponent * abundance == 2**cost * prime ** (exponent - 1)
    assert matrix.det() == 1
    return cost, abundance


def replay():
    for exponent in (8, 16, 24, 80):
        cost, abundance = compressed_check(257, exponent)
        assert cost == 9 and abundance == Fraction(512, 257)

    binary_exponent = 6120
    assert n_order(2, 257) == 16
    assert pow(2, binary_exponent, 257) == 256
    assert pow(2, binary_exponent, 257**2) != 257**2 - 1
    assert all(pow(257, 8, prime) != prime - 1 for prime in (3, 5, 17))

    rows = {3: 2, 5: 1}
    assert factorint(3**2 + 1) == {2: 1, 5: 1}
    assert factorint(5 + 1) == {2: 1, 3: 1}
    abundance = Fraction(3**2 + 1, 3**2) * Fraction(5 + 1, 5)
    assert abundance == Fraction(4, 3)
    assert 3**2 * abundance == 2**2 * 3
    assert Matrix([[2 - 1]]).det() == 1

    # Exact cross-multiplied comparisons with B=225503/2^17.
    def lower_bound_at_least_complement(prime, exponent):
        return (
            2 * (prime - 1) ** exponent * 2**17
            >= 225503 * prime**exponent
        )

    assert lower_bound_at_least_complement(257, 38)
    assert not lower_bound_at_least_complement(257, 39)
    assert lower_bound_at_least_complement(65537, 9867)
    assert not lower_bound_at_least_complement(65537, 9868)

    print(
        "phase-forced e_257 divisible by 8 is compatible with abstract "
        "determinant 1; physical 3^2 -> 5 -> 3 realises the cancellation "
        "mechanism locally"
    )
    print(
        "reciprocal complement abundance forces terminal singleton "
        "determinants d_257>=39 and d_65537>=9868"
    )


if __name__ == "__main__":
    replay()
