"""Exclude transfer phases three, four and six throughout 109/157."""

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
    floor_79 = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-79.py'))
    floor_79['verify']()
    factor, phase_at = binary['factor_counts'], caps['transfer_phase']
    abundance = earlier['abundance']
    q, prefix = caps['TRANSFER'], caps['COMMON'] + (157,)
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)
    known = {*prefix, q, 11, 79}
    assert (q % 3, q % 5, q**2 % 5) == (2, 2, 4)
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})

    saturated = 3 * 5 * 7
    counts = []
    for phase, roots, heavy_floor in (
        (3, (257, 311537, 70569649, 73870129), None),
        (4, (4365089, 58689313), q**4),
        (6, (641, 2689, 21377), q**30),
    ):
        assert len(set(roots)) == len(roots) and not set(roots) & known
        assert all(factor(p) == {p: 1} and pow(q, 1 << phase, p) == p - 1 for p in roots)
        quotient, remainder = divmod(q**(1 << phase) + 1, 2 * prod(roots))
        assert not remainder and quotient > 1 and gcd(quotient, 2 * prod(roots) * prod(known)) == 1

        # All named factors and the remaining quotient must be paid to
        # optional components. The quotient occupies at most the slots
        # left over after the named factors, so one component is large.
        free = 5 - len(roots) - 1
        heavy = quotient if heavy_floor is None else heavy_floor
        assert quotient >= heavy**(free + 1)
        ranges = []
        for p in roots:
            tail = 1
            while p**tail < 10**22:
                tail += 1
            ranges.append(earlier['power_boxes'](p, tail, low, saturated))
        fixed_upper = prod(map(abundance, (11**26, 79**42, q**(1 << phase), heavy)))
        for boxes in product(*ranges):
            lowers, uppers = zip(*boxes)
            lower = target / (fixed_upper * prod(uppers))
            upper = target / prod(lowers)
            assert upper > lower > 1
            if free == 1:
                assert not earlier['one_values'](lower, upper, low, saturated)
            elif free == 2:
                assert not earlier['first_values'](lower, upper, low, saturated)
        counts.append(prod(map(len, ranges)))
    assert counts == [24, 4, 32]
    print(f'{prefix}: transfer phases three, four and six are excluded in the eight-future case.')


if __name__ == '__main__':
    verify()
