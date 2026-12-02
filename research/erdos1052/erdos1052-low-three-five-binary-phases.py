"""Verify binary phase restrictions at low powers of three and five."""

from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory


PRIME_CERTIFICATES = {
    2932031007403: (3, ((2, 1), (3, 1), (7, 2), (43, 1), (127, 1), (337, 1), (5419, 1))),
    768614336404564651: (3, ((2, 1), (3, 1), (5, 2), (7, 1), (11, 1), (13, 1), (31, 1),
                             (41, 1), (61, 1), (151, 1), (331, 1), (1321, 1))),
    201487636602438195784363: (3, ((2, 1), (3, 1), (7, 1), (79, 1), (2731, 1), (8191, 1),
                                  (121369, 1), (22366891, 1))),
    415141630193: (3, ((2, 4), (103, 1), (251906329, 1))),
    77158673929: (11, ((2, 3), (3, 3), (7, 1), (73, 1), (699053, 1))),
    56713727820156410577229101238628035243: (3, ((2, 1), (3, 2), (7, 2), (19, 1), (43, 1),
                                              (73, 1), (127, 1), (337, 1), (5419, 1), (92737, 1),
                                              (649657, 1), (77158673929, 1))),
    4363953127297: (5, ((2, 7), (3, 1), (7, 2), (127, 1), (337, 1), (5419, 1))),
    18717738334417: (5, ((2, 4), (3, 2), (11, 1), (19, 1), (23, 1), (131, 1), (151, 1), (1367, 1))),
    11281292593: (5, ((2, 4), (3, 1), (163, 1), (1441883, 1))),
    165768537521: (3, ((2, 4), (5, 1), (47, 1), (2887, 1), (15271, 1))),
}


def prime(value):
    if value in PRIME_CERTIFICATES:
        witness, factors = PRIME_CERTIFICATES[value]
        assert prod(base**exponent for base, exponent in factors) == value - 1
        assert all(prime(base) for base, _ in factors)
        assert pow(witness, value - 1, value) == 1
        assert all(pow(witness, (value - 1)//base, value) != 1 for base, _ in factors)
        return True
    assert value < 10**10
    return value == 2 or (value > 2 and value % 2 == 1 and
                          all(value % divisor for divisor in range(3, isqrt(value) + 1, 2)))


def verify_odd_five():
    paths = {
        7: (43, 11, 3),
        13: (2731, 683, 3),
        19: (174763, 43691, 3),
        31: (715827883, 59, 3),
        37: (25781083, 920753, 3),
        43: (2932031007403, 83, 3),
        61: (768614336404564651, 2833, 109, 11, 3),
        67: (7327657, 281833, 41, 3),
        73: (1753, 877, 439, 11, 3),
        79: (201487636602438195784363, 43, 11, 3),
        97: (971, 3),
        103: (415141630193, 3),
        109: (104124649, 3067, 59, 3),
        127: (56713727820156410577229101238628035243, 11, 3),
        139: (4506937, 17, 3),
        151: (18717738334417, 2351, 3),
        157: (15073, 7537, 3769, 29, 3),
        163: (11281292593, 11, 3),
        181: (1811, 3),
        193: (6563, 3),
    }
    assert set(paths) == {index for index in range(7, 199, 6) if prime(index)}
    for index, path in paths.items():
        assert 5 not in path and path[-1] == 3 and all(prime(q) for q in path)
        assert (pow(2, index, path[0]) + 1) % path[0] == 0
        assert all((parent+1) % child == 0 for parent, child in zip(path, path[1:]))
    assert (2**5 + 1) % 9 == 6 and pow(2, 6, 9) == 1
    assert Fraction(15, 8) / (1 + Fraction(1, 8)) == Fraction(5, 3) > Fraction(3, 2)
    print('Odd powers-of-five binary exponents have no prime divisor below 199.')


def verify_three(directory):
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    capped_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    upper = Fraction(9, 8)
    states, _ = capped_gap(
        upper / (1 + Fraction(1, 2**11)), upper,
        helpers['next_vertices'], helpers['could_be_prime'], base=3, budget=1, omit_three=True,
    )
    assert states == 28
    assert upper < Fraction(6, 5) and upper < Fraction(24, 17) < Fraction(32, 17)
    assert upper - Fraction(1, 2**24) < upper / (1 + Fraction(1, 2**32))
    assert prime(65537) and 65538 % (9 * 11) == 0 and 12 % 3 == 0

    data = {
        3: (2, (), {}),
        4: (0, (17,), {17: (1, 2, ())}),
        5: (1, (11,), {11: (2, 1, ())}),
        7: (1, (43,), {43: (2, 0, (11,)), 11: (2, 1, ())}),
        8: (0, (257,), {257: (1, 1, (43,)), 43: (2, 0, (11,)), 11: (2, 1, ())}),
    }
    for exponent, (direct, roots, rows) in data.items():
        assert 2**exponent + 1 == 3**direct * prod(roots)
        children = []
        for q, (twos, threes, outgoing) in rows.items():
            assert q != 3 and prime(q)
            assert q + 1 == 2**twos * 3**threes * prod(outgoing)
            children.extend(outgoing)
        assert sorted((*roots, *children)) == sorted(rows)
        assert direct + sum(row[1] for row in rows.values()) == 2
    print(f'Transfer nine leaves exactly the binary closure exponents {list(data)}.')

    assert 2**9 + 1 == 3**3 * 19
    assert all(prime(q) for q in (19, 5)) and 20 % 5 == 0 and 6 % 3 == 0
    assert (2**25 + 1) % 4051 == 0 and 4052 % 1013 == 0 and 1014 % 13**2 == 0
    assert all(prime(q) for q in (4051, 1013, 13))
    assert (2**49 + 1) % 4363953127297 == 0 and 4363953127298 % 19**2 == 0
    assert prime(4363953127297)
    print('Odd exponents with transfer 27 must be prime.')


def verify_global_five(split):
    blocked = set((*split['BLOCKED'][5], 5))
    low = {u for u in blocked if split['mantissa'](5**u) <= Fraction(4, 3)}
    assert low == {1, 4, 7, 10, 13, 16, 19, 22, 25, 28}
    print(f'Powers of five excluded in every binary phase: {sorted(low - {1, 4})}.')


def verify_residual_widths(directory, transfer, binary_rows, expected_counts, survivors):
    residuals = run_path(str(directory / 'erdos1052-four-row-transfer-replay.py'))['residuals']
    cost = transfer.bit_length()
    assert len(expected_counts) == cost - 1
    assert transfer % (2**cost - transfer) != 0  # One row has a nonintegral value.
    for width, count in zip(range(2, cost + 1), expected_counts):
        rows, states = residuals(transfer, tighten=True, width=width, forbidden=set(binary_rows))
        assert states == count and rows == [values for values in survivors if len(values) == width]


def verify_six_twenty_five(directory, split):
    rows = {
        397: (1, 0, (199,)), 199: (3, 2, ()),
        2113: (1, 0, (7, 151)), 7: (3, 0, ()),
        151: (3, 0, (19,)), 19: (2, 1, ()),
    }
    assert split['transfer_exponent'](11, 1, (397, 2113), rows) == 4
    verify_residual_widths(directory, 625, rows, (1, 2, 2, 5, 9, 11, 14, 11, 4), [])
    print('Transfer 625 has no residual completion at a=22.')


def verify_fifth_power_of_five(directory):
    # The split-layer check has already excluded a = 2m with m odd.
    # In every other phase the binary forest fills the simple valuation at 3.
    verify_residual_widths(directory, 5**5, (3,), (1, 2, 3, 8, 36, 378, 1362, 10479, 454, 21, 10), [])
    print('Transfer 3125 is impossible in every phase.')


def verify_twenty_five_and_wall(directory, split, complete):
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    verify_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    for center, copies, bits, expected in (
        (Fraction(75, 64), 2, 40, 1804),
        (Fraction(375, 256), 3, 50, 52534),
    ):
        radius = Fraction(1, 1 << bits)
        states, _ = verify_gap(center - radius, center, helpers['next_vertices'],
                               helpers['could_be_prime'], base=5, budget=copies, omit_three=True)
        assert states == expected
        assert center - center / (1 + Fraction(1, 2**199)) < radius
        print(f'{copies} copies of 5: odd-phase gap at {center}, {states:,} states.')

    center = Fraction(5, 4)
    for lower, upper in ((center - Fraction(1, 2**40), center),
                         (center, center + Fraction(1, 2**33))):
        states, _ = verify_gap(lower, upper, helpers['next_vertices'], helpers['could_be_prime'],
                               base=5, budget=1, omit_three=True)
        assert states == 547
    assert center * Fraction(3, 2**42) < Fraction(1, 2**40)
    assert center / (2**36 - 1) < Fraction(1, 2**33)
    assert all(not prime(index) or index % 8 not in (1, 3) for index in range(74, 83))

    # At transfer 125, the first power of index 9 is allowed and the next is not.
    rows = {
        13: (1, 0, (7,)), 7: (3, 0, ()),
        37: (1, 0, (19,)), 19: (2, 1, ()),
        109: (1, 1, (11,)), 11: (2, 0, (3,)), 3: (2, 0, ()),
    }
    assert split['transfer_exponent'](9, 1, (13, 37, 109), rows) == 3
    split['seed_prime'](27, 279073)
    split['forced_children'](279073, 139537)
    split['forced_children'](139537, 7)

    # At high dyadic part, the gap bounds the seed parent of 3 independently of the odd index.
    parent_limit = 3 * 2**49
    assert Fraction(375, 256) * (Fraction(1, 2**64) + Fraction(1, parent_limit)) < Fraction(1, 2**50)
    assert parent_limit < 2**51

    # At a=10, the residual excludes 3, 7 and 41 and includes a repeated 5.
    assert (2**10 + 1, 41 + 1, 3 + 1, 7 + 1) == (25 * 41, 2 * 3 * 7, 4, 8)
    for powers in ((25, 11, 13), (25, 13, 17, 29, 37), (25, 19, 13, 17)):
        assert prod(Fraction(value + 1, value) for value in powers) < Fraction(32, 25)
    assert (11 + 1) % 3 == 0

    # At a=18, replay every possible residual width and verify the resulting number.
    verify_residual_widths(directory, 125, rows, (1, 5, 37, 123, 910, 1543), [(79, 157, 313, 625)])
    powers = (2**18, *rows, 79, 157, 313, 625)
    assert all(prime(base) for base in (*rows, 2, 5, 79, 157, 313))
    assert prod(value + 1 for value in powers) == 2 * prod(powers)
    assert prod(powers) == 146361946186458562560000

    if complete:
        replay = run(['gp', '-fq', str(directory / 'erdos1052-transfer243-pratt-sieve.gp')],
                     capture_output=True, text=True, check=True)
        assert not replay.stderr.strip(), replay.stderr
        assert 'Certified 37 Fermat stages for transfers supported on 5.' in replay.stdout
        print(replay.stdout.strip())
        with TemporaryDirectory() as work:
            binary = Path(work) / 'parent-sieve'
            source = directory / 'erdos1052-fermat-five-parent-sieve.cpp'
            run(['c++', '-O3', '-std=c++20', source, '-o', binary], check=True)
            run([binary], check=True)
        print('Transfer 25 is impossible. Transfer 125 gives only Wall\'s known number.')


def verify_twenty_seven(directory, deep):
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    capped_gap = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))['verify_gap']
    bound = Fraction(27, 16)
    states, _ = capped_gap(
        bound / (1 + Fraction(1, 2**53)), bound, helpers['next_vertices'],
        helpers['could_be_prime'], base=3, budget=2, omit_three=True,
    )
    assert states == 23304

    def seed_roots(indices, root):
        assert root != 3 and prime(root)
        assert all((pow(2, index, root) + 1) % root == 0 for index in indices)

    def successors(parent, copies, *children):
        assert all(child != 3 and prime(child) for child in children)
        assert (parent + 1) % (3**copies * prod(children)) == 0

    seed_roots((11,), 683)
    seed_roots((13,), 2731)
    successors(2731, 0, 683)
    successors(683, 2, 19)
    successors(19, 0, 5)
    successors(5, 1)

    seed_roots((17,), 43691)
    seed_roots((19,), 174763)
    successors(174763, 0, 43691)
    successors(43691, 1, 11, 331)
    successors(11, 1)
    successors(331, 0, 83)
    successors(83, 1)

    seed_roots((23,), 2796203)
    successors(2796203, 1, 5419)
    successors(5419, 0, 271)
    successors(271, 0, 17)
    successors(17, 2)

    seed_roots((29,), 3033169)
    seed_roots((31,), 715827883)
    successors(715827883, 0, 3033169)
    successors(3033169, 0, 5, 43331)
    successors(43331, 1, 23)
    successors(23, 1)

    seed_roots((37,), 25781083)
    successors(25781083, 0, 920753)
    successors(920753, 3)

    seed_roots((41,), 8831418697)
    seed_roots((43,), 2932031007403)
    successors(2932031007403, 0, 8831418697)
    successors(8831418697, 0, 252283)
    successors(252283, 0, 1069)
    successors(1069, 0, 107)
    successors(107, 3)

    seed_roots((47,), 165768537521)
    successors(165768537521, 0, 7, 7)

    for k, excluded, cutoff, expected in ((4, {17}, 7, 768), (8, {11, 43, 257}, 5, 1458)):
        def pure(roots, last, limit):
            for value, children in helpers['next_vertices'](roots, last, limit):
                if value not in excluded:
                    yield value, children

        def could_be_prime(value):
            return value not in excluded and helpers['could_be_prime'](value)

        centre = Fraction(3, 2) * (1 + Fraction(1, 2**k))
        states, _ = capped_gap(centre / (1 + Fraction(1, 2**(k * cutoff))), centre,
                               pure, could_be_prime, base=3, budget=1, omit_three=True)
        assert states == expected

    seed_roots((12,), 241)
    successors(241, 0, 11, 11)
    seed_roots((20,), 61681)
    successors(61681, 0, 30841)
    successors(30841, 0, 2203)
    successors(2203, 0, 19, 29)
    successors(19, 0, 5)
    successors(29, 0, 5)
    seed_roots((24,), 673)
    successors(673, 0, 337)
    successors(337, 0, 13, 13)

    seed_roots((16,), 65537)
    successors(65537, 2, 11, 331)
    seed_roots((32,), 641)
    successors(641, 1, 107)

    assert Fraction(32, 17) > bound
    assert Fraction(9, 4) / (1 + Fraction(1, 2**12)) > bound
    centre = Fraction(9, 8)
    assert centre * (1 + Fraction(1, 2**64)) < min(Fraction(6, 5), centre + Fraction(1, 2**24))
    assert centre / (1 + Fraction(1, 2**64)) > centre - Fraction(1, 2**24)

    print('Transfer 27 excludes odd a and all even phases below dyadic part 64.')
    if deep:
        states, _ = capped_gap(
            bound / (1 + Fraction(1, 2**64)), bound, helpers['next_vertices'],
            helpers['could_be_prime'], base=3, budget=3, omit_three=True,
        )
        assert states == 1655729
        print(f'Transfer 27 is impossible in every phase. Final gap used {states} states.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    directory = Path(__file__).parent
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--deep', action='store_true', help='replay the large three-return gap')
    parser.add_argument('--complete-five', action='store_true', help='also replay the Fermat parent sieve')
    args = parser.parse_args()
    split = run_path(str(directory / 'erdos1052-three-five-split-layer-prices.py'))
    split['verify_prices']()
    split['verify_allocations']()
    split['verify_small_five_indices']()
    verify_odd_five()
    verify_three(directory)
    verify_global_five(split)
    verify_six_twenty_five(directory, split)
    verify_fifth_power_of_five(directory)
    verify_twenty_seven(directory, args.deep)
    verify_twenty_five_and_wall(directory, split, args.complete_five)
