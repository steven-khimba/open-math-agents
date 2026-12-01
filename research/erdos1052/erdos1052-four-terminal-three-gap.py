"""Verify uncapped abundance gaps at powers of three and five."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    directory = Path(__file__).parent
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    charged = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))
    gap_helpers = run_path(str(directory / 'erdos1052-five-power-unary-gaps.py'))
    forest_gap = gap_helpers['forest_gap']

    lower = Fraction(1979, 1000)
    states = forest_gap(lower, Fraction(2), None, charged['next_with_charge'],
                        helpers['next_vertices'], helpers['could_be_prime'],
                        base=3, terminal_cap=4, allow_forks=True)
    assert states == 428
    assert Fraction(99, 50) * (1 - Fraction(1, 3**7)) > lower
    assert Fraction(93, 50) * (1 - Fraction(1, 3**18)) * (1 - Fraction(1, 3**4)) > Fraction(3673, 2000)
    assert Fraction(199, 100) * (1 - Fraction(1, 3**27)) * (1 - Fraction(1, 3**5)) > lower
    print(f'Four-terminal power-of-three gap [{lower}, 2): {states} states.')

    five_power_gaps = (
        (Fraction(997, 500), Fraction(1999, 1000), 84),
        (2 - Fraction(1, 2**52), Fraction(2), 846),
    )
    for lower, upper, expected in five_power_gaps:
        states = forest_gap(lower, upper, None, charged['next_with_charge'],
                            helpers['next_vertices'], helpers['could_be_prime'],
                            base=5, terminal_cap=3, allow_forks=True)
        assert states == expected
        print(f'Three-terminal power-of-five gap with forks [{lower}, {upper}): {states} states.')

    def next_five_rows(roots, charge, cutoff, horizon):
        candidate_budget = 0
        least_successor = 10
        while least_successor <= horizon + 1:
            candidate_budget += 1
            least_successor *= 5
        yield from charged['next_with_charge'](
            roots, candidate_budget, cutoff, horizon, helpers['next_vertices'],
            helpers['could_be_prime'], 5,
        )

    cases_without_three = (
        (4, Fraction(1469, 1000), Fraction(2), 80),
        (3, Fraction(1436, 1000), Fraction(3, 2), 33),
    )
    for terminals, lower, upper, expected in cases_without_three:
        states = gap_helpers['bounded_forest_gap'](
            lower, upper, None, next_five_rows, omit_three=True, terminal_cap=terminals,
            allow_forks=True,
        )
        assert states == expected
        print(f'{terminals}-terminal power-of-five gap without 3 [{lower}, {upper}): {states} states.')
    assert Fraction(99, 50) * (1 - Fraction(1, 5**5)) * Fraction(3, 4) * Fraction(60, 62) > Fraction(1436, 1000)
    assert Fraction(99, 50) * (1 - Fraction(1, 5**5)) > Fraction(1979, 1000)
    assert Fraction(199, 100) * (1 - Fraction(1, 5**5)) > Fraction(1989, 1000)

    parent_gaps = ((29, 1989, 56), (41, 1979, 23), (47, 1979, 48), (59, 1979, 38))
    for parent, thousandths, expected in parent_gaps:
        def next_rows(roots, pending, cutoff, horizon):
            for prime, children, _ in next_five_rows(roots, None, cutoff, horizon):
                if pending and prime > parent:
                    continue
                if (3 in children) == (prime == parent):
                    yield prime, children, pending and prime != parent

        lower = Fraction(thousandths, 1000)
        states = gap_helpers['bounded_forest_gap'](
            lower, Fraction(2), True, next_rows, omit_three=False, terminal_cap=4,
            allow_forks=True,
        )
        assert states == expected
        print(f'Power-of-five gap with parent {parent} of 3 [{lower}, 2): {states} states.')


if __name__ == '__main__':
    verify()
