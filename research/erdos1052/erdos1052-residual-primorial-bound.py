"""Check the finite arithmetic for residual caps at powers of three and primorials."""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    source = Path(__file__).with_name('erdos1052-residual-transfer-nine.py')
    cap = run_path(str(source))

    simple = (5, 7, 11, 13, 17, 19, 29, 37, 41, 53, 61)
    assert len(set(simple)) == len(simple)
    assert all(all(p % d for d in range(3, isqrt(p) + 1, 2)) for p in simple)
    cost = sum(cap['valuation_two'](p + 1) for p in simple)
    abundance = prod(Fraction(p + 1, p) for p in simple)
    assert cost == 15 and abundance == Fraction(699795210240, 345759596039) > 2
    assert (3**10).bit_length() == cost + 1
    upper = cap['abundance_cap'](3**9)
    excluded = [u for u in range(1, 10) if upper(3**u) < cap['residual_target'](3**u)]
    assert excluded == [2, 7]
    print('The residual cost cap excludes exactly u=2 and u=7 for powers of three.')

    # Sum of 1/q^4 over mandatory small bases: enlarge to all odd integers >=3.
    mandatory_reciprocals = Fraction(1, 3**4) + Fraction(1, 6 * 3**3)
    assert mandatory_reciprocals == Fraction(1, 54)
    # Seven dyadic prime intervals, then at most 8x+10 residual bases beyond 128x.
    first_intervals = Fraction(2 * 7, 40)
    tail = (8 + Fraction(10, 16)) / 128
    tail_reciprocals = first_intervals + tail
    assert tail_reciprocals == Fraction(7, 20) + Fraction(69, 1024)
    cap_product = 1 / ((1 - mandatory_reciprocals) * (1 - tail_reciprocals))
    assert cap_product < Fraction(16, 9)
    powers = [3**j for j in range(7)]
    mantissas = sorted(Fraction(power, 1 << (power.bit_length() - 1)) for power in powers)
    assert max(right / left for left, right in zip(mantissas, [*mantissas[1:], 2])) == Fraction(9, 8)
    print('Fourth-power primorial family: explicit residual cap below 16/9 for x >= 2^40.')


if __name__ == '__main__':
    verify()
