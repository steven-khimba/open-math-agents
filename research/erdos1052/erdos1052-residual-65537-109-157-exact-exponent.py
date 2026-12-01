"""Fix the exponent at 65537 throughout the direct 109/157 branch."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 109, 157)
BASE = 65_537
EXPONENT = 128
TAIL_COUNT = 8


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    lower_bound = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-q5.py'))
    lower_bound['verify']()

    target = Fraction(1 << 17, BASE) / prod(Fraction(w + 1, w) for w in PREFIX)
    assert target == Fraction(56_952_064, 56_951_653)

    # If k ordered components remain and their abundance target is A>1,
    # their least value w satisfies w <= k A/(A-1). For w>k this follows
    # from (1+1/w)^k <= w/(w-k), and for w<=k the bound is immediate.
    # With earlier components w_i, the unreduced numerator of A is
    # target.numerator * product(w_i); its numerator minus denominator
    # is a positive integer. Hence w_j <= (8 P)^(2^(j-1)) by induction.
    bound_base = TAIL_COUNT * target.numerator
    penultimate_cap = bound_base ** (1 << (TAIL_COUNT - 2))
    last_cap = bound_base ** (1 << (TAIL_COUNT - 1))
    assert penultimate_cap < BASE**EXPONENT
    assert last_cap < BASE**(2 * EXPONENT)

    # The previously certified divisibility leaves only this exponent,
    # and even the seventh component is strictly smaller than its power.
    print(f'{PREFIX}: the last component is exactly {BASE}^{EXPONENT}.')


if __name__ == '__main__':
    verify()
