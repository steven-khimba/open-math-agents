"""Regression checks for the segmented prefix abundance bounds."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify():
    directory = Path(__file__).parent
    core = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    least_power = core['least_periodic_power']

    # Saturated 5 rejects 37^2, but the next even exponent is feasible.
    assert 37**2 % 5 == 4 and 37**4 % 5 == 1
    assert least_power(37, 2, 1, 5, 4, parity=0) == 37**4
    assert least_power(37, 2, 1, 5, 4) == 37**3
    # Without a certified periodic restriction the bound may use 37^2.
    assert least_power(37, 2, 1, 1, 2, parity=0) == 37**2
    # When a whole parity class is forbidden the search terminates.
    assert least_power(7, 1, 1, 3, 2, parity=1) == 7
    assert least_power(5, 1, 1, 3, 2, parity=1) is None
    assert least_power(5, 1, 1, 3, 2, parity=0) == 25

    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    # The odd components of 90 are 5 and 9. Both bounds must retain
    # the exact completion when the candidate predicate is a finite set.
    known = {
        'TARGET': Fraction(4, 3), 'COST': 2, 'RESERVED': set(),
        'SMALL_SIMPLE_LIMIT': 0, 'twos': binary['twos'],
        'avoids_reserved': lambda value: value in (5, 9),
    }
    survivors = core['verify_prefixes'](
        ((5,),), known, gaps['primes_below'], binary['factor_counts'], 7,
        segment_limit=30, factor_limit=100,
        minimum_exponents={3: 2}, minimum_repeated=1,
    )
    assert (5,) in survivors


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    verify()
