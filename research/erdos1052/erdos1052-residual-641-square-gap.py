"""Force a further small repeated base in the cost-19 residual at 641²."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


SEED = 641
RECEIVER_CUTOFF = 8_000
RESIDUAL_COST = 19


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor = binary['factor_counts']
    gap = run_path(str(directory / 'erdos1052-pure-prime-layer-gap.py'))['verify_gap']

    bulk = Fraction(RECEIVER_CUTOFF, RECEIVER_CUTOFF - 1)
    exceptions = tuple(p for p in range(2 * SEED - 1, 2 * RECEIVER_CUTOFF - 1, 2 * SEED)
                       if factor(p) == {p: 1})
    assert exceptions == (7691, 15383)
    exception_bounds = tuple(Fraction(p + 1, p - 1) for p in exceptions)
    assert all(bound > bulk for bound in exception_bounds)
    removed = (1 + Fraction(1, SEED**2)) * prod(exception_bounds) * bulk**(
        RESIDUAL_COST - 1 - len(exceptions)
    )
    target = Fraction(2**RESIDUAL_COST, SEED**2)
    lower, upper = Fraction(1_272_926, 10**6), Fraction(1280, 1000)
    assert lower < target / removed <= target < upper < Fraction(4, 3)
    states, horizon = gap(lower, upper, omit_three=True)
    assert states == 55
    print(f'Pure gap checked in {states} states (horizon {horizon:,}).')
    print('Residual input 641 squared requires another repeated base below 8000.')


if __name__ == '__main__':
    verify()
