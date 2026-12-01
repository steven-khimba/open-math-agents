"""Exclude the valuation-two exponent case at 65537 throughout 109/157."""

from fractions import Fraction
from math import ceil, prod
from pathlib import Path
from runpy import run_path


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    earlier = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11.py'))
    phases = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-q.py'))
    phases['verify']()
    factor = binary['factor_counts']
    abundance = earlier['abundance']
    q, prefix = fermat['TRANSFER'], caps['COMMON'] + (157,)
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)

    incoming = {p: sum(factor(w + 1).get(p, 0) for w in prefix) for p in (3, 5, 7, 11, 79)}
    assert incoming == {3: 1, 5: 1, 7: 1, 11: 1, 79: 1}
    assert {3, 5, 7} <= set(prefix)
    large = fermat['verify_phase_two_factor'](factor)
    assert {17, large}.isdisjoint({*prefix, q, 11, 79})
    assert (q % 3, 11 % 3, 17 % 3, large % 3, 79 % 5) == (2, 2, 2, 2, 4)
    assert 17**2 % 5 == large**2 % 5 == 4
    assert 17**4 < low

    # The fixed q, 11, 79, 17 and large powers are all squares.
    # Their successors cannot supply either 11 or 79, since minus
    # one is a nonresidue at each of these primes. After the fixed
    # prefix supplies, the three optional successors must pay the
    # product 11^25 * 79^41. Each odd successor is at most its atom.
    assert 11 % 4 == 79 % 4 == 3
    heavy = 79**13
    assert heavy**3 < 11**25 * 79**41

    # Only two optional components other than the large supplier
    # remain. Relax primality but retain the necessary residues.
    saturated = 3 * 5 * 7
    fixed_upper = prod(map(abundance, (q**4, 11**26, 79**42, large**4, heavy)))
    ranges = earlier['power_boxes'](17, 16, low, saturated)
    assert len(ranges) == 3
    for p17_lower, p17_upper in ranges:
        lower = target / (fixed_upper * p17_upper)
        upper = target / p17_lower
        assert upper > lower > 1
        assert not earlier['first_values'](lower, upper, low, saturated)
    print(f'{prefix}: the exponent at 65537 is divisible by thirty-two.')


if __name__ == '__main__':
    verify()
