"""Replay the three exact local blocks behind the X=9 singleton case.

These are physical terminal cut ledgers, not complete unitary perfect
numbers and not assertions that an exterior funding graph exists.
"""

from fractions import Fraction
from importlib.machinery import SourceFileLoader
from math import prod
from pathlib import Path


DIRECTORY = Path(__file__).parent
ledger = SourceFileLoader(
    "ledger", str(DIRECTORY / "erdos1052-exact-ledger-check.py")
).load_module()


BLOCKS = (
    # exponent at 5, physical rows, exterior input, expected cost/abundance
    (2, (3**2, 5**2, 13, 7), 3**2 * 5, 6, Fraction(64, 45)),
    (3, (3**2, 5**3, 7), 5**2, 5, Fraction(32, 25)),
    (4, (3**2, 5**4, 313, 157, 79), 3**2 * 5**2, 8, Fraction(256, 225)),
)


EXPECTED_SUCCESSORS = {
    9: {2: 1, 5: 1},
    25: {2: 1, 13: 1},
    13: {2: 1, 7: 1},
    7: {2: 3},
    125: {2: 1, 3: 2, 7: 1},
    625: {2: 1, 313: 1},
    313: {2: 1, 157: 1},
    157: {2: 1, 79: 1},
    79: {2: 4, 5: 1},
}


def prime_power(value):
    factors = ledger.factor(value)
    assert len(factors) == 1, (value, factors)
    return next(iter(factors.items()))


def replay():
    for exponent, rows, exterior_input, expected_cost, expected_abundance in BLOCKS:
        bases = [prime_power(row)[0] for row in rows]
        assert len(bases) == len(set(bases)), (exponent, bases)

        successors = {}
        for row in rows:
            factors = ledger.factor(row + 1)
            assert factors == EXPECTED_SUCCESSORS[row], (row, factors)
            successors[row] = factors

        cost = sum(factors[2] for factors in successors.values())
        abundance = prod(
            (Fraction(row + 1, row) for row in rows), start=Fraction(1)
        )
        assert cost == expected_cost
        assert abundance == expected_abundance
        assert exterior_input * abundance == 2**cost

        # Every odd successor factor is received inside the block. Exterior
        # input fills exactly the remaining valuations at repeated bases.
        required = {
            prime: row_exponent for prime, row_exponent in map(prime_power, rows)
        }
        supplied = {prime: 0 for prime in required}
        for factors in successors.values():
            for prime, valuation in factors.items():
                if prime != 2:
                    supplied[prime] += valuation
        for prime, valuation in ledger.factor(exterior_input).items():
            supplied[prime] += valuation
        assert supplied == required, (exponent, supplied, required)

        print(
            f"e5={exponent}: rows={rows}, input={exterior_input}, "
            f"cost={cost}, abundance={abundance}"
        )


if __name__ == "__main__":
    replay()
