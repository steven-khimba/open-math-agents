"""Replay for the Fermat downstream-closure charge and countermodel."""

from fractions import Fraction
from math import gcd

from sympy import Matrix


def replay():
    bound = Fraction(225503, 2**17)
    matrix = Matrix(((1, -1), (0, 4)))
    costs = Matrix((2, 27))
    exterior = Matrix((1, 1)).T * matrix
    assert tuple(exterior) == (1, 3)

    determinant = int(matrix.det())
    adjugate = matrix.adjugate()
    coefficients = adjugate * costs
    reduced = determinant // gcd(determinant, int(coefficients[0]))
    assert determinant == 4
    assert adjugate == Matrix(((4, 1), (0, 1)))
    assert tuple(coefficients) == (35, 27)
    assert reduced == 4

    abundance_257 = Fraction(4 * 107, 257)
    abundance_107 = Fraction(2**27, 107**4)
    total = abundance_257 * abundance_107
    assert abundance_257 > 1 and abundance_107 > 1
    assert total == Fraction(2**29, 257 * 107**3)
    assert total < bound

    # Exact threshold consequences inherited from the closure theorem.
    assert 2 * Fraction(256, 257) ** 38 >= bound
    assert 2 * Fraction(256, 257) ** 39 < bound
    assert 2 * Fraction(65536, 65537) ** 9867 >= bound
    assert 2 * Fraction(65536, 65537) ** 9868 < bound

    print(
        "downstream closure charge: full h_257=4 while initial SCC "
        "determinant=1; exact abundance remains below reciprocal complement"
    )


if __name__ == "__main__":
    replay()
