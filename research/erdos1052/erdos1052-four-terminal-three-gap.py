"""Verify uncapped abundance gaps at powers of three and five."""

from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify(deep=False):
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

    def next_supported_rows(base, roots, cutoff, horizon):
        candidate_budget = 0
        least_successor = 2 * base
        while least_successor <= horizon + 1:
            candidate_budget += 1
            least_successor *= base
        yield from charged['next_with_charge'](
            roots, candidate_budget, cutoff, horizon, helpers['next_vertices'],
            helpers['could_be_prime'], base,
        )

    def next_five_rows(roots, charge, cutoff, horizon):
        yield from next_supported_rows(5, roots, cutoff, horizon)

    cases_without_three = (
        (4, Fraction(1469, 1000), Fraction(2), 80),
        (3, Fraction(1436, 1000), Fraction(3, 2), 33),
        (5, Fraction(1490, 1000), Fraction(3, 2), 127),
        (6, Fraction(1495, 1000), Fraction(3, 2), 268),
        (7, Fraction(1499, 1000), Fraction(3, 2), 526),
        (8, Fraction(3, 2) - Fraction(1, 2**14), Fraction(3, 2), 1798),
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
    for window, gap in ((1990, 1490), (1995, 1495), (1999, 1499)):
        assert Fraction(window, 1000) * (1 - Fraction(1, 5**6)) > Fraction(4 * gap, 3000)
    assert Fraction(39999, 20000) * (1 - Fraction(1, 5**7)) > 2 - Fraction(4, 3 * 2**14)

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

    bounded_gap = gap_helpers['bounded_forest_gap']
    terminal_cases = ((5, 5, 30), (5, 7, 63), (5, 11, 620), (6, 5, 64), (6, 7, 274))
    for cap, missing, expected in terminal_cases:
        def without_terminal(roots, charge, cutoff, horizon):
            for prime, children, remaining in next_supported_rows(3, roots, cutoff, horizon):
                if prime != missing or children:
                    yield prime, children, remaining

        states = bounded_gap(Fraction(1979, 1000), Fraction(2), None, without_terminal,
                             omit_three=True, terminal_cap=cap, allow_forks=True)
        assert states == expected
        print(f'{cap}-terminal power-of-three gap without terminal {missing}: {states} states.')

    parent_bounds = ((5, 29, 1979, 691), (7, 13, 1979, 1411), (5, 19, 1990, 1278))
    for child, maximum, thousandths, expected in parent_bounds:
        def without_small_parent(roots, charge, cutoff, horizon):
            for prime, children, remaining in next_supported_rows(3, roots, cutoff, horizon):
                if child not in children or prime > maximum:
                    yield prime, children, remaining

        lower = Fraction(thousandths, 1000)
        states = bounded_gap(lower, Fraction(2), None, without_small_parent,
                             omit_three=True, terminal_cap=5, allow_forks=True)
        assert states == expected
        print(f'Five-terminal power-of-three gap without a parent of {child} up to {maximum}: {states} states.')

    tail_verifier = run_path(str(directory / 'erdos1052-uncapped-terminal-tail.py'))['verifier']()
    five_without_three = tail_verifier((5,), (3,))
    states = five_without_three(Fraction(151, 100), Fraction(2), omit_three=True)
    assert states == 1495
    print(f'Unrestricted power-of-five gap without simple 3 [151/100, 2): {states} states.')
    three_without_five = tail_verifier((3,), (5,))
    states = three_without_five(Fraction(1979, 1000), Fraction(2), omit_three=True)
    assert states == 4787
    print(f'Unrestricted power-of-three gap without terminal 5 [1979/1000, 2): {states} states.')

    if deep:
        cases = ((5, Fraction(19, 10), 273242), (7, Fraction(199, 100), 1000141))
        for missing, lower, expected in cases:
            states = tail_verifier((3,), (missing,))(lower, Fraction(2), omit_three=True)
            assert states == expected
            print(f'Unrestricted power-of-three gap without terminal {missing} [{lower}, 2): {states} states.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--deep', action='store_true', help='also replay the larger sparse-tail searches')
    verify(deep=parser.parse_args().deep)
