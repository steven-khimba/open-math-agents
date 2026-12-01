#!/usr/bin/env python3
"""Reduce the two-simple case beginning with 5 to the pair (5, 17)."""

from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    factor = SOURCE['FACTOR']
    primes = tuple(p for p in range(3, 805, 2) if factor(p) == {p: 1})
    THIRTEEN['TWO_SIMPLE']['verify_pair_limits'](primes)
    candidates = tuple(p for p in primes if 5 < p and p % 4 == 1)
    assert len(candidates) == 66
    survivors = {}
    for second in candidates:
        result = THIRTEEN['propagate'](second, primes, factor, first=5, floors={3: 4})
        if result is not None:
            survivors[second] = result
    assert survivors == {
        17: ({5: 1, 17: 1}, {3: 5, 7: 3, 11: 3, 13: 3}),
        37: ({5: 1, 37: 1}, {3: 4}),
        41: ({5: 1, 41: 1}, {3: 4}),
    }
    branch = SOURCE['ORDERED']['branch']
    for second, expected in ((37, (49, 2224)), (41, (35, 1105))):
        fixed, floors = survivors.pop(second)
        result = branch(fixed, floors, factor, THIRTEEN['first_exponent'])
        assert result == expected, (second, result)
    print('Only pair (5, 17) survives among the 66 two-simple cases starting with 5.')


if __name__ == '__main__':
    verify()
