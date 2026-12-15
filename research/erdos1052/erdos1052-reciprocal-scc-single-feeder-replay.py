"""Exact replay for the single feeder of the nine-row reciprocal SCC.

This verifies a physical forward-closed block, its local seed obstruction,
and a short pure-unary ancestry ending at a locally binary-eligible prime.
It also verifies that the resulting seed phase collides with the saturated
5-column. It does not assert that the block embeds in a unitary perfect number.
"""

from collections import Counter
from fractions import Fraction
from importlib.machinery import SourceFileLoader
from math import gcd, prod
from pathlib import Path

from sympy import Matrix, factorint, isprime, n_order


DIRECTORY = Path(__file__).parent
ledger = SourceFileLoader(
    "ledger", str(DIRECTORY / "erdos1052-exact-ledger-check.py")
).load_module()


ROWS = {
    3: 14,
    29: 3,
    5: 5,
    271: 1,
    16493: 1,
    17: 1,
    2749: 1,
    11: 1,
    521: 1,
    225503: 1,
}


def replay():
    assert all(isprime(prime) for prime in ROWS)
    successors = {
        prime: Counter(factorint(prime**exponent + 1))
        for prime, exponent in ROWS.items()
    }
    assert successors[225503] == Counter({2: 5, 3: 5, 29: 1})

    supplied = Counter()
    cost = 0
    for factors in successors.values():
        cost += factors[2]
        supplied.update(
            {prime: valuation for prime, valuation in factors.items() if prime != 2}
        )
    required = Counter(ROWS)
    assert required - supplied == Counter({225503: 1})
    assert not (supplied - required)
    assert supplied[5] == required[5] == 5
    assert cost == 18

    values = [prime**exponent for prime, exponent in ROWS.items()]
    abundance = Fraction(prod(value + 1 for value in values), prod(values))
    assert abundance == Fraction(2**18, 225503)
    assert 2**18 - 225503 == 36641
    assert factorint(36641) == {11: 1, 3331: 1}

    assert n_order(2, 225503) == 112751
    assert factorint(2 * 7047 - 1) == {17: 1, 829: 1}
    assert factorint(4 * 7047 - 1) == {71: 1, 397: 1}
    assert factorint(8 * 7047 - 1) == {5: 3, 11: 1, 41: 1}
    assert factorint(16 * 7047 - 1) == {137: 1, 823: 1}

    assert factorint(2 * 225503 - 1) == {3: 1, 5: 1, 107: 1, 281: 1}
    assert factorint(4 * 225503 - 1) == {11: 1, 43: 1, 1907: 1}
    parent = 2**10 * 225503 - 1
    assert parent == 230915071 and isprime(parent)
    assert n_order(2, parent) == 115457535

    unary_parent = 2**20 * 225503 - 1
    unary_seed = 2 * unary_parent - 1
    assert unary_parent == 236457033727 and isprime(unary_parent)
    assert unary_seed == 472914067453 and isprime(unary_seed)
    assert unary_parent + 1 == 2**20 * 225503
    assert unary_seed + 1 == 2 * unary_parent
    assert n_order(2, unary_seed) == 157638022484
    seed_exponent = 78819011242
    assert 2 * seed_exponent == n_order(2, unary_seed)
    assert pow(2, seed_exponent, unary_seed) == unary_seed - 1
    assert seed_exponent % 4 == 2
    assert pow(2, seed_exponent, 5) == 4

    matrix = Matrix(((12, -1, -4), (-4, 3, -1), (-3, -1, 5)))
    costs = Matrix((5, 6, 2))
    determinant = int(matrix.det())
    coefficients = matrix.adjugate() * costs
    assert determinant == 93
    assert tuple(coefficients) == (150, 459, 219)
    assert tuple(
        determinant // gcd(determinant, int(value)) for value in coefficients
    ) == (31, 31, 31)

    print(
        "single feeder: q=225503, cost=18, input=q, gap=36641, "
        "ord_q(2)=112751"
    )
    print(
        "pure unary ancestry: 472914067453 -> 236457033727 -> 225503; "
        "binary phase a=78819011242 (mod 157638022484) forces 5 | 2^a+1"
    )
    print(
        "SCC determinant=93, adj(M)c=(150,459,219), "
        "reduced denominators=(31,31,31)"
    )


if __name__ == "__main__":
    replay()
