"""Exact replay of the Wall stopped-closure abundance decomposition.

This is a finite regression on one known unitary perfect number.  It does not
prove the general cut identities or model an unbounded family.
"""

from collections import Counter, deque
from fractions import Fraction
from importlib.machinery import SourceFileLoader
from math import prod
from pathlib import Path


DIRECTORY = Path(__file__).parent
ledger = SourceFileLoader(
    "ledger", str(DIRECTORY / "erdos1052-exact-ledger-check.py")
).load_module()


def abundance(rows, values):
    return prod(
        (Fraction(values[prime] + 1, values[prime]) for prime in rows),
        start=Fraction(1),
    )


def replay():
    name, binary_exponent, odd_rows = ledger.EXAMPLES[-1]
    assert name == "Wall" and binary_exponent == 18
    exponents = dict(odd_rows)
    values = {prime: prime**exponent for prime, exponent in odd_rows}
    successors = {
        prime: ledger.factor(values[prime] + 1) for prime in exponents
    }
    seed = ledger.factor(2**binary_exponent + 1)
    assert seed == Counter({5: 1, 13: 1, 37: 1, 109: 1})

    forest = set()
    queue = deque(
        prime for prime in seed if prime != 2 and exponents[prime] == 1
    )
    while queue:
        prime = queue.popleft()
        if prime in forest:
            continue
        forest.add(prime)
        queue.extend(
            child
            for child in successors[prime]
            if child != 2 and exponents[child] == 1
        )

    assert forest == {3, 7, 11, 13, 19, 37, 109}
    forest_cost = sum(successors[prime][2] for prime in forest)
    forest_abundance = abundance(forest, values)
    assert forest_cost == 12
    assert forest_abundance == Fraction(102400, 52429)

    binary_outputs = Counter(
        {prime: valuation for prime, valuation in seed.items() if prime != 2}
    )
    for prime in forest:
        binary_outputs.update(
            {
                child: valuation
                for child, valuation in successors[prime].items()
                if child != 2
            }
        )
    repeated_transfer = Counter(
        {
            prime: valuation
            for prime, valuation in binary_outputs.items()
            if exponents[prime] > 1
        }
    )
    assert repeated_transfer == Counter({5: 3})

    closure = {5, 79, 157, 313}
    assert values[5] == 625
    assert successors[5] == Counter({2: 1, 313: 1})
    assert successors[313] == Counter({2: 1, 157: 1})
    assert successors[157] == Counter({2: 1, 79: 1})
    assert successors[79] == Counter({2: 4, 5: 1})
    closure_cost = sum(successors[prime][2] for prime in closure)
    closure_abundance = abundance(closure, values)
    assert closure_cost == 7
    assert closure_abundance == Fraction(128, 125)
    assert 5**3 * closure_abundance == 2**closure_cost

    all_odd = set(exponents)
    assert forest | closure == all_odd
    assert forest.isdisjoint(closure)
    total_abundance = abundance(all_odd, values)
    assert forest_cost + closure_cost == binary_exponent + 1
    assert forest_abundance * closure_abundance == total_abundance
    assert total_abundance == Fraction(
        2 ** (binary_exponent + 1), 2**binary_exponent + 1
    )

    # At X=1000 the repeated row 5^4 is low, so the former closure is the
    # whole residual.  Its exterior input is 5^3 and it has no odd output.
    low_boundary = 5**3
    residual_output = 1
    delta = 2**closure_cost * residual_output - low_boundary
    assert delta == 3
    assert low_boundary * closure_abundance == 2**closure_cost * residual_output

    print(
        "Wall replay: forest cost=12 abundance=102400/52429; "
        "four-row block cost=7 abundance=128/125; total abundance="
        "524288/262145."
    )
    print(
        "X<625: block is the stopped closure and residual is empty; "
        "X=1000: block is residual with L=125, J=1, Delta=3."
    )

    # In 87360 every odd row is in the binary forest, which has full odd
    # abundance and consumes all a+1 dyadic copies.
    name_87360, exponent_87360, rows_87360 = ledger.EXAMPLES[3]
    assert name_87360 == "87360" and exponent_87360 == 6
    values_87360 = {prime: prime**exponent for prime, exponent in rows_87360}
    successors_87360 = {
        prime: ledger.factor(value + 1) for prime, value in values_87360.items()
    }
    forest_87360 = set(values_87360)
    assert forest_87360 == {3, 5, 7, 13}
    assert sum(successors_87360[prime][2] for prime in forest_87360) == 7
    assert abundance(forest_87360, values_87360) == Fraction(128, 65)

    # In 90 and at X>=9, the repeated row 3^2 is low.  The binary forest and
    # high stopped closure are empty; the two odd rows form the whole residual.
    name_90, exponent_90, rows_90 = ledger.EXAMPLES[2]
    assert name_90 == "90" and exponent_90 == 1
    values_90 = {prime: prime**exponent for prime, exponent in rows_90}
    successors_90 = {
        prime: ledger.factor(value + 1) for prime, value in values_90.items()
    }
    residual_90 = set(values_90)
    assert residual_90 == {3, 5}
    assert sum(successors_90[prime][2] for prime in residual_90) == 2
    assert abundance(residual_90, values_90) == Fraction(4, 3)
    assert 3 * abundance(residual_90, values_90) == 2**2

    print(
        "87360 replay: full binary forest cost=7 abundance=128/65; "
        "90 replay: two-row residual cost=2 abundance=4/3."
    )


if __name__ == "__main__":
    replay()
