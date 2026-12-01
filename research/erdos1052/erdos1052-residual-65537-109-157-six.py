"""Exclude six future components anywhere after 3, 5, 7, 13, 109, 157."""

from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    bounds = run_path(str(directory / 'erdos1052-residual-65537-109-157-six-bounds.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    bounds['verify']()
    prefix, q, abundance = bounds['PREFIX'], bounds['TRANSFER'], bounds['abundance']
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    assert target == Fraction(56_952_064, 56_951_653)
    assert 17 - sum(binary['twos'](value + 1) for value in prefix) == 8

    # At phase at least five the odd successor of 65537 lies on
    # at most two new bases. One component exceeds q^15. It costs
    # one because its base is 1 mod 64, as do the three compulsory
    # repeats. The remaining two components have total cost four.
    huge = q**15
    assert (q**32 + 1) // 2 > huge**2
    cap = prod(map(abundance, (q**32, 11**26, 79**26, huge)))
    assert target > cap
    low = ceil(1 / (target - 1))
    # If the two smaller components start at x, their combined
    # abundance is at most (1 + 1/x)^2 < 1/(1 - 2/x).
    high = floor(2 * target / (target - cap))
    assert (low, high) == (138_569, 277_138) and high < huge

    # Relax both prime-power tests. Saturation at 3, 5 and 7
    # still requires odd values 1 mod 3 and gcd(w+1, 35)=1.
    checked = 0
    nonempty = 0
    for first in range(low + (1 - low) % 6, high + 1, 6):
        cost = binary['twos'](first + 1)
        if cost >= 4 or gcd(first + 1, 35) != 1:
            continue
        relative = target / abundance(first)
        assert relative > cap
        lower = max(first + 1, ceil(1 / (relative - 1)))
        upper = floor(1 / (relative / cap - 1))
        checked += 1
        if lower > upper:
            continue
        nonempty += 1
        for second in range(lower + (1 - lower) % 6, upper + 1, 6):
            assert binary['twos'](second + 1) + cost != 4 or gcd(second + 1, 35) != 1
    assert (checked, nonempty) == (13_857, 1)
    print(f'{prefix}: the six-future case is excluded after {checked:,} relaxed first values.')


if __name__ == '__main__':
    verify()
