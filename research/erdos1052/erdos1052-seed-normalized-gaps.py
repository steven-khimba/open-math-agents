"""Verify seed-normalized abundance gaps for powers of 7, 47 and 97."""

from fractions import Fraction
from math import isqrt
from pathlib import Path
from runpy import run_path


CASES = (
    ((7,), (1182, 1500, 8685), (1182, 1500, 8685), 1894),
    ((47,), (1321, 1500, 40), (1221, 1226, 30), 1956),
    ((97,), (1331, 1500, 35), (1166, 1176, 12), 1868),
    ((47, 97), (1331, 1500, 59), (1171, 1176, 14), 1876),
)


# The first prime divides 2**(2*d)+1. Every next prime divides its predecessor plus one.
ODD_PART_WITNESSES = (
    (7, (29, 5)), (9, (37, 19, 5)), (11, (397, 199, 5)),
    (13, (53, 3)), (17, (137, 3)), (19, (229, 5)), (23, (1013, 3)),
    (29, (107367629, 5)), (31, (8681, 3)), (37, (149, 5)),
    (41, (10169, 5)), (43, (173, 3)), (47, (3761, 3)),
)


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def verify_seed():
    assert pow(2, 3, 7) == pow(2, 23, 47) == 1
    assert 97 % 3 == 1
    assert all(small_prime(p) for p in (3, 5, 17, 257, 43, 11, 65537, 641, 107))
    assert 2**2 + 1 == 5 and 6 == 2 * 3
    assert 2**4 + 1 == 17 and 18 == 2 * 3**2
    assert 2**8 + 1 == 257 and 258 == 2 * 3 * 43 and 44 == 4 * 11 and 12 == 4 * 3
    assert 2**16 + 1 == 65537 and 65538 % 9 == 0
    assert (2**32 + 1) % 641 == 0 and 642 == 2 * 3 * 107 and 108 == 4 * 3**3

    assert pow(2, 10, 25) == 24
    restricted = {7, 47, 97}
    for divisor, path in ODD_PART_WITNESSES:
        assert path[-1] in (3, 5)
        assert all(small_prime(p) and p not in restricted for p in path)
        assert pow(2, 2 * divisor, path[0]) == path[0] - 1
        assert all((p + 1) % q == 0 for p, q in zip(path, path[1:]))
    assert (2**6 + 1) % 13 == 0 and 13 + 1 == 2 * 7
    assert Fraction(8, 5) * Fraction(14, 13) == Fraction(112, 65)


def verify_seven(by_support):
    # Excluding thirteen and the path above it leaves an abundance below 1.086.
    cap = Fraction(543, 500)
    check_without_thirteen = by_support((7,), (13,))
    assert check_without_thirteen(cap, Fraction(3, 2), omit_three=True) == 1194
    assert check_without_thirteen(Fraction(1087, 1000), Fraction(1111, 1000), omit_three=True) == 222
    component = Fraction(112, 65)
    assert component * Fraction(1087, 1000) / (
        Fraction(1873, 1000) - component * Fraction(1087, 1000)
    ) == 121744
    assert 121744 < 2**18 and Fraction(947, 500) < component * Fraction(1111, 1000)

    # A fork at the parent of thirteen requires another child at least 31.
    assert 2 * 13 * 31 - 1 >= 727
    small_children = [p for p in range(7, 31) if small_prime(p) and p % 3 == 1]
    assert small_children == [7, 13, 19] and (19 + 1) % 5 == 0
    unary_candidates = [2**cost * 13 * 7**charge - 1
                        for cost in (1, 3, 5) for charge in (0, 1)
                        if 2**cost * 13 * 7**charge - 1 < 727]
    assert 2**7 * 13 - 1 >= 727 and 2 * 13 * 7**2 - 1 >= 727
    assert sorted(p for p in unary_candidates if small_prime(p)) == [103, 181]
    assert pow(2, 51, 103) == 1
    assert pow(2, 180, 181) == 1 and all(pow(2, 180 // q, 181) != 1 for q in (2, 3, 5))
    assert Fraction(8, 5) * Fraction(1025, 1024) * cap * Fraction(14, 13) * Fraction(728, 726) < Fraction(47, 25)

    # The terminal-tail verifier proves the loss bound for additional light primes.
    inflated = Fraction(591, 500) * Fraction(175, 174)
    assert Fraction(8, 5) * Fraction(1025, 1024) * inflated < Fraction(381, 200)
    assert Fraction(4, 3) * Fraction(129, 128) * inflated < Fraction(381, 200)
    assert Fraction(4, 3) * Fraction(130, 129) * Fraction(2**64 + 1, 2**64) * inflated < Fraction(381, 200)
    verify_forced_thirteen_chain(by_support, cap)


def unary_parent_primes(child, bound):
    candidates = []
    odd = child
    while 2 * odd - 1 < bound:
        factor = 2
        while factor * odd - 1 < bound:
            prime = factor * odd - 1
            if small_prime(prime):
                candidates.append(prime)
            factor *= 4
        odd *= 7
    return sorted(candidates)


def verify_forced_thirteen_chain(by_support, remainder_cap):
    assert 2 * 181 * 31 - 1 >= 1447
    assert unary_parent_primes(181, 1447) == []
    base = Fraction(112, 65) * remainder_cap
    assert base * Fraction(1025, 1024) * Fraction(182, 181) * Fraction(1448, 1446) < Fraction(1887, 1000)

    # The only candidate extra children in a fork with successor below 8301 are 31 and 37.
    assert 2 * 103 * 41 - 1 >= 8300 and 2 * 103 * 31**2 - 1 >= 8300
    assert sorted(p for p in range(31, 41) if small_prime(p) and p % 3 == 1) == [31, 37]
    assert 37 + 1 == 2 * 19 and 19 + 1 == 4 * 5
    assert 2 * 103 * 31 - 1 == 6385 and 6385 % 5 == 0
    assert 8 * 103 * 31 - 1 >= 8300 and 2 * 103 * 31 * 7 - 1 >= 8300
    assert unary_parent_primes(103, 8300) == [823]
    assert base * Fraction(16385, 16384) * Fraction(104, 103) * Fraction(8301, 8299) < Fraction(189, 100)
    assert pow(2, 411, 823) == 1

    # 7**3 has too low a mantissa, and 7**4 already requires a >= 14 in this phase.
    assert Fraction(7**3, 256) < Fraction(189, 100) and 7**4 > 2**10 + 1
    chain_cap = Fraction(2363, 2000)
    assert by_support((7,))(chain_cap, Fraction(3, 2), omit_three=True,
                            required_parents=((13, 103), (103, 823))) == 58655
    assert Fraction(8, 5) * Fraction(16385, 16384) * chain_cap < Fraction(9453, 5000)
    print('Powers of seven: forced chain checked in 58,655 states. New cutoff 1.8906.', flush=True)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    verify_seed()
    source = Path(__file__).with_name('erdos1052-uncapped-terminal-tail.py')
    by_support = run_path(str(source))['verifier']()
    three = Fraction(4, 3)
    five_to_three = Fraction(8, 5)
    upper_seed_factor = three * Fraction(130, 129)
    for support, (l0, u0, c0), (l1, u1, c1), left in CASES:
        check = by_support(support)
        lower0, upper0 = Fraction(l0, 1000), Fraction(u0, 1000)
        lower1, upper1 = Fraction(l1, 1000), Fraction(u1, 1000)
        assert check(lower0, upper0, omit_three=True) == c0
        if (lower1, upper1) != (lower0, upper0):
            assert check(lower1, upper1, omit_three=True) == c1
        else:
            assert c1 == c0

        lower = Fraction(left, 1000)
        upper = min(Fraction(2), three * upper0, five_to_three * upper1)
        assert upper_seed_factor * lower0 < lower < upper
        assert three * lower0 / (lower - three * lower0) < 128
        assert five_to_three * lower1 / (lower - five_to_three * lower1) < 1024
        assert upper_seed_factor * lower0 / (lower - upper_seed_factor * lower0) < 2**64
        right_bracket = ')' if upper == 2 else ']'
        print(f'{support}: no transfer >65 with mantissa in [{lower}, {upper}{right_bracket}.', flush=True)

    lower0 = Fraction(CASES[0][1][0], 1000)
    separate_lower = Fraction(8, 5)
    assert upper_seed_factor * lower0 < separate_lower
    assert three * lower0 / (separate_lower - three * lower0) < 128
    assert upper_seed_factor * lower0 / (separate_lower - upper_seed_factor * lower0) < 2**64

    verify_seven(by_support)


if __name__ == '__main__':
    verify()
