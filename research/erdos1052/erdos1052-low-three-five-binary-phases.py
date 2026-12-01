"""Verify binary phase restrictions at low powers of three and five."""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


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


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    directory = Path(__file__).parent
    split = run_path(str(directory / 'erdos1052-three-five-split-layer-prices.py'))
    split['verify_prices']()
    split['verify_allocations']()
    split['verify_small_five_indices']()
    verify_odd_five()
    verify_three(directory)
    verify_global_five(split)
