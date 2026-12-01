"""Exclude the valuation-fifteen exponent case at 65537 throughout 109/157."""

from fractions import Fraction
from itertools import product
from math import ceil, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    earlier = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11.py'))
    phase_five = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-q5.py'))
    phase_five['verify']()
    factor, phase_at = binary['factor_counts'], caps['transfer_phase']
    abundance = earlier['abundance']
    q, prefix = caps['TRANSFER'], caps['COMMON'] + (157,)
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)

    known = {*prefix, q, 11, 79}
    roots = (3604481, 1562050561)
    phase_exponent = 1 << 15
    assert len(set(roots)) == 2 and not set(roots) & known
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})
    for p in roots:
        assert factor(p) == {p: 1}
        assert pow(q, phase_exponent, p) == p - 1
        assert pow(q, phase_exponent, p**2) != p**2 - 1

    # The odd quotient after removing the two roots lies on at most
    # three other bases. It exceeds q^36, so one component exceeds q^12.
    heavy = q**12
    assert phase_exponent >= 40 and q**4 > 2 * prod(roots)
    saturated = 3 * 5 * 7
    fixed_upper = prod(map(abundance, (q**128, 11**26, 79**42, heavy)))
    ranges = [earlier['power_boxes'](p, tail, low, saturated) for p, tail in zip(roots, (5, 4))]
    assert [len(boxes) for boxes in ranges] == [3, 4]
    for boxes in product(*ranges):
        lowers, uppers = zip(*boxes)
        lower = target / (fixed_upper * prod(uppers))
        upper = target / prod(lowers)
        assert upper > lower > 1
        assert not earlier['first_values'](lower, upper, low, saturated)
    print(f'{prefix}: transfer phase fifteen at 65537 is excluded.')


if __name__ == '__main__':
    verify()
