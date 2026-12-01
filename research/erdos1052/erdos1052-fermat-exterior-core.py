"""Verify one-sided gaps for Fermat residuals with exterior core 3^2 or 3^3."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    verify_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    width = Fraction(1, 1 << 52)
    cases = (
        (2, 5, (11075, 183399921026107)),
        (3, 7, (107015, 7810354835413626)),
    )
    for exponent, required_prime, expected in cases:
        core = 3**exponent
        target = Fraction(2 * core, core + 1)
        states, horizon = verify_gap(target - width, target, helpers['next_vertices'],
                                     helpers['could_be_prime'], base=3, budget=exponent,
                                     required_prime=required_prime)
        assert (states, horizon) == expected
        print(f'Exterior core 3^{exponent}: gap at {target} from below, '
              f'{states:,} states, horizon {horizon:,}.')


if __name__ == '__main__':
    verify()
