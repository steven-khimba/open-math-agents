"""Exact uncapped abundance gaps for the two closed two-row residual anchors."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
PURE = run_path(str(DIRECTORY / 'erdos1052-pure-forest-gap.py'))
SEARCH = run_path(str(DIRECTORY / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']

CASES = (
    ((9, 5), Fraction(3, 2), 1, (66, 798)),
    ((27, 7), Fraction(27, 16), 3, (257, 480)),
)


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimisation')
    radius = Fraction(1, 2**40)
    for anchor, target, budget, expected in CASES:
        excluded_simple = anchor[1]

        def pure_vertices(roots, cutoff, horizon):
            for prime, children in PURE['next_vertices'](roots, cutoff, horizon):
                if prime != excluded_simple:
                    yield prime, children

        def could_be_prime(candidate):
            return candidate not in (3, excluded_simple) and PURE['could_be_prime'](candidate)

        result = SEARCH(
            target - radius, target + radius, pure_vertices, could_be_prime,
            base=3, budget=budget, omit_three=True,
        )
        assert result == expected, (anchor, result, expected)
        states, horizon = result
        print(f'{anchor}: gap at {target} verified, {states} states, horizon {horizon}')


if __name__ == '__main__':
    verify()
