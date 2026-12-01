"""Verify gaps for up to three unary terminals with unrestricted returns to 5."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    charged = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))
    unary_gap = run_path(str(directory / 'erdos1052-five-power-unary-gaps.py'))['unary_gap']
    cases = (
        (Fraction(997, 500), Fraction(1999, 1000), 84),
        (2 - Fraction(1, 1 << 52), Fraction(2), 820),
    )
    for lower, upper, expected in cases:
        states = unary_gap(lower, upper, None, charged['next_with_charge'],
                           helpers['next_vertices'], helpers['could_be_prime'])
        assert states == expected
        print(f'Unbounded return gap [{lower}, {upper}): {states:,} states.', flush=True)


if __name__ == '__main__':
    verify()
