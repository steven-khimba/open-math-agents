"""Exclude the all-simple optional tail at the narrow 109 branch."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


def verify():
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    residual = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    replay = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    q = residual['TRANSFER']
    prefix = residual['NARROW_PREFIX']
    abundance = residual['abundance']
    source_target = Fraction(1 << 17, q)
    residual['verify_short_continuation'](replay, binary, source_target)
    target = source_target / prod(map(abundance, prefix))
    low = (1 / (target - 1)).__ceil__()

    # A low phase at 11 or 79 would require an optional repeated
    # component below this lower bound as a simple prime.
    for base, p, phase in ((11, 61, 1), (11, 7321, 2), (79, 3121, 1)):
        assert p < low and binary['factor_counts'](p) == {p: 1}
        assert pow(base, 1 << phase, p) == p - 1
    assert binary['factor_counts'](q) == {q: 1}
    fixed = set(prefix) | {11, 79, 6299}
    assert all((p - 1) % 32 for p in fixed)

    # The 65537 successor must use an optional base, and the 11 and
    # 79 successors can only use optional bases or 65537. Neither of
    # the latter successors can have odd part supported only at
    # 65537. That would force a power of 65537 to equal 1/2 modulo
    # its own base, contrary to the following order checks.
    for p, multiple in ((11, 2), (79, 13)):
        assert pow(q, multiple, p) == 1
        assert pow(pow(2, -1, p), multiple, p) != 1

    # If all three optional components were simple, they would have
    # distinct suppliers at 65537, 11 and 79. The latter two have
    # successors 2*q^h*r. When h>0, the order tests below give
    # h = 1+v_q(e) by LTE, hence q^h <= q*e in all cases. As e>=16
    # and p^e/e increases, r >= p^16/(32*q).
    for p, index in ((11, 15), (79, 13)):
        assert pow(p, 1 << index, q) == q - 1
        assert pow(p, 1 << index, q*q) != q*q - 1
    optional_bounds = (q**32 // 2, 11**16 // (32*q), 79**16 // (32*q))
    fixed_bounds = (q**32, 11**16, 79**16, 6299**16)
    assert prod(map(abundance, (*optional_bounds, *fixed_bounds))) < target
    print(f'{prefix}: at least one of the three optional components is repeated.')


if __name__ == '__main__':
    verify()
