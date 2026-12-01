"""Exclude the valuation-five exponent case at 65537 throughout 109/157."""

from fractions import Fraction
from itertools import product
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    earlier = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11.py'))
    phase_two = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-q2.py'))
    phase_two['verify']()
    factor, phase_at = binary['factor_counts'], caps['transfer_phase']
    abundance = earlier['abundance']
    q, prefix = caps['TRANSFER'], caps['COMMON'] + (157,)
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)

    known = {*prefix, q, 11, 79}
    roots = (1409, 194843724289)
    assert len(set(roots)) == 2 and not set(roots) & known
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})
    assert all(factor(p) == {p: 1} and pow(q, 32, p) == p - 1 for p in roots)
    quotient, remainder = divmod(q**32 + 1, 2 * prod(roots))
    assert not remainder and gcd(quotient, 2 * prod(roots) * prod(known)) == 1
    # The two fixed recipients use two optional slots. One of the
    # three other slots is at least the cube root of the quotient.
    heavy = q**9
    assert quotient > heavy**3

    saturated = 3 * 5 * 7
    fixed_upper = prod(map(abundance, (q**32, 11**26, 79**42, heavy)))
    ranges = [earlier['power_boxes'](p, tail, low, saturated) for p, tail in zip(roots, (10, 3))]
    assert [len(boxes) for boxes in ranges] == [5, 2]
    for boxes in product(*ranges):
        lowers, uppers = zip(*boxes)
        lower = target / (fixed_upper * prod(uppers))
        upper = target / prod(lowers)
        assert upper > lower > 1
        assert not earlier['first_values'](lower, upper, low, saturated)
    print(f'{prefix}: the exponent at 65537 is divisible by one hundred twenty-eight.')


if __name__ == '__main__':
    verify()
