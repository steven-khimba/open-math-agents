"""Verify split-layer return prices for powers of three and five at k=2."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


SCALE = 1 - Fraction(1, 2**25)
NO_THREE_CAP = Fraction(151, 100)
BLOCKED = {
    3: (1, 2, 3, 4, 5, 6, 7, 9, 12, 14, 19, 24, 26, 31, 36, 38, 43,
        48, 50, 53, 55, 60, 65, 67, 72, 77, 79),
    5: (1, 2, 4, 7, 10, 13, 16, 19, 22, 25, 28),
}
FORCED = {(3, 8): (4, 3), (3, 11): (7, 3), (5, 3): (1, 1), (5, 5): (1, 3)}


def mantissa(value):
    return Fraction(value, 1 << (value.bit_length() - 1))


def lower_abundance(numerator):
    centre = mantissa(numerator)
    if not 1 <= centre * SCALE <= centre / SCALE < 2:
        return Fraction(1)
    return centre * SCALE


def verify_prices():
    directory = Path(__file__).parent
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    capped_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']

    def pure_without_five(roots, cutoff, horizon):
        for prime, children in helpers['next_vertices'](roots, cutoff, horizon):
            if prime != 5:
                yield prime, children

    def prime_without_five(prime):
        return prime != 5 and helpers['could_be_prime'](prime)

    radius = Fraction(1, 2**24)
    for copies, expected in ((1, 66), (2, 268)):
        centre = mantissa(3**copies)
        assert 1 < centre - radius < centre * SCALE
        assert centre / SCALE < centre + radius < 2
        states, _ = capped_gap(
            centre - radius, centre + radius, pure_without_five, prime_without_five,
            base=3, budget=copies, omit_three=True,
        )
        assert states == expected
        print(f'{copies} copies of three in a unit-normalized half: {states} states.')

    assert lower_abundance(27) > Fraction(5, 3)
    assert lower_abundance(15) > Fraction(5, 3)
    assert lower_abundance(2) == 1 and 2 * SCALE > Fraction(5, 3)
    pure_centre = Fraction(5, 4)
    assert Fraction(1245, 1000) < pure_centre * SCALE
    assert pure_centre / SCALE < Fraction(1252, 1000) < Fraction(4, 3)


def allocations(prime, exponent):
    maximum = mantissa(prime**exponent) * (Fraction(5, 6) if prime == 3 else 1)
    minimum_left, minimum_right = (4, 2) if prime == 3 else (1, 1)
    for left in range(minimum_left, exponent):
        first = lower_abundance(prime**left)
        for right in range(minimum_right, exponent - left):
            second = lower_abundance(5 * prime**right)
            product = first * second
            if product >= maximum:
                continue
            if prime == 5 and min(first, second) >= NO_THREE_CAP:
                continue
            yield (left, right), product, maximum


def verify_allocations():
    for prime in (3, 5):
        blocked = []
        for exponent in range(1, 81):
            allowed = list(allocations(prime, exponent))
            if not allowed:
                blocked.append(exponent)
            if (prime, exponent) in FORCED:
                (split, lower, maximum), = allowed
                assert split == FORCED[prime, exponent]
                assert sum(split) == exponent - 1
                assert lower * Fraction(16, 13) > maximum
        assert tuple(blocked) == BLOCKED[prime]
        print(f'Transfer exponents excluding a large prime layer at {prime}: {blocked}.')

    # At (5, 5), the only allocation accounts for the complete forest.
    # Neither half can contain 3, but the whole forest must contain it.
    assert max(mantissa(5), mantissa(5**4)) / SCALE < Fraction(4, 3)
    assert mantissa(5**5) * (1 - Fraction(1, 5**5)) > NO_THREE_CAP
    print('The forced split at 5^5 is also impossible by the position of 3.')

    allowed = []
    for residue in (1, 3, 5, 7):
        chi_eight = 1 if residue in (1, 7) else -1
        undivided = (-chi_eight * pow(2, (residue + 1) // 2, 3)) % 3
        divided = (chi_eight * pow(2, (residue + 1) // 2, 3) * 2) % 3
        assert undivided == divided
        if undivided == 1:
            allowed.append(residue)
    assert allowed == [1, 3]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    verify_prices()
    verify_allocations()
