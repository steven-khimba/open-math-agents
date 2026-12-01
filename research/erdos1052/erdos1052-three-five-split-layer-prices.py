"""Verify split-layer return prices for powers of three and five at k=2."""

from fractions import Fraction
from math import isqrt, prod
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


def small_prime(value):
    return value == 2 or (value > 2 and value % 2 == 1 and
                          all(value % divisor for divisor in range(3, isqrt(value) + 1, 2)))


def seed_prime(index, prime):
    assert prime != 5 and small_prime(prime)
    assert (pow(4, index, prime) + 1) % prime == 0


def forced_children(parent, *children):
    for child in children:
        assert child != 5 and small_prime(child)
    assert (parent + 1) % prod(children) == 0


def transfer_exponent(index, direct, roots, rows):
    assert 4**index + 1 == 5**direct * prod(roots)
    children = []
    total = direct
    for prime, (cost, copies, successors) in rows.items():
        assert prime != 5 and small_prime(prime)
        assert prime + 1 == (1 << cost) * 5**copies * prod(successors)
        children.extend(successors)
        total += copies
    assert sorted((*roots, *children)) == sorted(rows)
    return total


def verify_small_five_indices():
    eligible = tuple(q for q in range(3, 73, 2) if small_prime(q) and (q == 5 or q % 8 in (1, 3)))
    assert eligible == (3, 5, 11, 17, 19, 41, 43, 59, 67)
    for index, prime in ((17, 137), (41, 10169), (43, 173), (59, 1181), (67, 15152453)):
        seed_prime(index, prime)
        assert prime % 3 == 2

    seed_prime(19, 525313)
    forced_children(525313, 262657)
    forced_children(262657, 11, 11939)
    forced_children(11, 3)
    forced_children(11939, 3)

    seed_prime(9, 109)
    seed_prime(3, 13)
    forced_children(13, 7)
    forced_children(109, 11)
    forced_children(11, 3)
    maximum = max(mantissa(5**u) for u in (*BLOCKED[5], 5))
    assert prod(Fraction(prime + 1, prime) for prime in (13, 7, 109, 11, 3)) > maximum

    remainder, residue = divmod(4**25 + 1, 5**3)
    assert residue == 0 and remainder % 5 != 0 and remainder % 3 == 1
    seed_prime(5, 41)
    assert remainder % 41 == 0 and 41 % 3 == 2

    seed_prime(121, 3389)
    forced_children(3389, 3, 113)
    forced_children(113, 3)

    terminal_seven = {7: (3, 0, ())}
    rows = {
        1: (1, (), {}),
        3: (1, (13,), {13: (1, 0, (7,)), **terminal_seven}),
        5: (2, (41,), {41: (1, 0, (3, 7)), 3: (2, 0, ()), **terminal_seven}),
        11: (1, (397, 2113), {
            397: (1, 0, (199,)), 199: (3, 2, ()), 2113: (1, 0, (7, 151)),
            151: (3, 0, (19,)), 19: (2, 1, ()), **terminal_seven,
        }),
    }
    for index, parent in ((3, 13), (5, 41), (11, 2113)):
        assert 7 in rows[index][2][parent][2]
    retained = {index: transfer_exponent(index, *data) for index, data in rows.items()}
    assert retained == {1: 1, 3: 1, 5: 2, 11: 4}
    excluded = set((*BLOCKED[5], 5)) - set(retained.values())
    assert excluded == {5, 7, 10, 13, 16, 19, 22, 25, 28}
    print(f'Power-of-five exponents excluding the entire a=2m phase: {sorted(excluded)}.')


def verify_small_three_indices():
    paths = {
        7: (29, 5),
        11: (397, 199, 5),
        13: (157, 79, 5),
        17: (26317, 13159, 5),
        19: (229, 5),
        23: (277, 139, 5),
        29: (107367629, 5),
        31: (5581, 2791, 349, 5),
        37: (149, 5),
        41: (10169, 5),
        43: (173, 29, 5),
        47: (3761, 19, 5),
        9: (37, 19, 5),
    }
    assert set(paths) - {9} == {q for q in range(7, 53, 2) if small_prime(q)}
    assert (4**5 + 1) % 25 == 0
    for index, path in paths.items():
        seed_prime(index, path[0])
        assert path[-1] == 5
        for parent, child in zip(path, path[1:]):
            assert child != 3 and small_prime(child) and (parent+1) % child == 0

    assert 4 + 1 == 5 and 4**3 + 1 == 5 * 13
    assert all(small_prime(prime) for prime in (5, 7, 13))
    assert 5 + 1 == 2 * 3 and 13 + 1 == 2 * 7 and 7 + 1 == 8
    print(f'Power-of-three exponents excluding the entire a=2m phase: {list(BLOCKED[3][1:])}.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    verify_prices()
    verify_allocations()
    verify_small_five_indices()
    verify_small_three_indices()
