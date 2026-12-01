"""Close the residual prefix (3, 5, 7, 13, 73, 961, 1201, 91513)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 961, 1201, 91513)
TRANSFER = 65537


def verify_stalled_prefix():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor_counts = binary['factor_counts']

    def abundance(value):
        return Fraction(value + 1, value)

    def cap(floors):
        return prod(abundance(prime ** exponent) for prime, exponent in floors.items())

    supplied = Counter({TRANSFER: 1})
    used = {}
    for value in PREFIX:
        [(prime, exponent)] = factor_counts(value).items()
        assert prime not in used
        used[prime] = exponent
        supplied.update({p: e for p, e in factor_counts(value + 1).items() if p != 2})

    assert 2**16 + 1 == TRANSFER and binary['binary_group'](16, TRANSFER, set()) == set()
    assert supplied == {TRANSFER: 1, 3: 1, 7: 1, 13: 1, 37: 2, 601: 1, 45757: 1}
    saturated = {3, 7, 13}
    assert all(used[p] == supplied[p] == 1 for p in saturated)
    assert used[5] == 1
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == target.denominator % 3 == 2
    assert 17 - sum(binary['twos'](value + 1) for value in PREFIX) == 6
    # Saturation at 3 forces every successor to be 2 modulo 3.
    # Four compulsory bases leave zero or two optional slots.
    required = {37, 601, 45757, TRANSFER}
    known = required | used.keys()
    low = ceil(1 / (target - 1))
    assert low == 72_740_826

    def fresh_divisors(value, divisors):
        assert (value + 1) % (2 * prod(divisors)) == 0
        for index, divisor in enumerate(divisors):
            assert divisor > 1 and gcd(divisor, prod(known)) == 1
            assert gcd(divisor, prod(divisors[:index])) == 1

    assert 37**5 < low and 601**2 < low and 45757 < low and TRANSFER < low
    assert (37**6 + 1) % 13 == (601**3 + 1) % 7 == (45757**3 + 1) % 7 == 0
    assert (37**10 + 1) % 25 == (45757**2 + 1) % 25 == 0
    assert TRANSFER % 3 == 2
    floors = {37: 7, 601: 4, 45757: 4, TRANSFER: 2}

    # The two disjoint successor groups each require an optional slot.
    # The smaller recipient must have unit cost when all six slots are used.
    for exponent, small, small_exponent, large in (
        (7, 19, 8, 2498207293),
        (8, 17, 8, 103308219233),
    ):
        assert factor_counts(small) == {small: 1}
        assert small**6 < low
        assert small % 3 == 2 or binary['twos'](small + 1) > 1
        fresh_divisors(37**exponent, (small, large))
        assert cap(floors | {37: exponent, small: small_exponent}) * abundance(large) < target
    fresh_divisors(37**9, (19, 43, 199))
    floors[37] = 11

    # For even e, the successor of TRANSFER**e contains the successor
    # of TRANSFER**(2**v_2(e)).
    assert TRANSFER**2 + 1 == 2 * 5 * 8681 * 49477
    assert all(factor_counts(p) == {p: 1} and p not in known for p in (8681, 49477))
    assert 8681 < low and 49477 < low and 8681 % 3 == 2
    fresh_divisors(8681**2, (3701, 10181))
    assert gcd(3701 * 10181, 8681 * 49477) == 1
    assert cap(floors | {8681: 4, 49477: 2}) < target
    large = 542584411746660593
    assert TRANSFER**4 + 1 == 2 * 17 * large
    fresh_divisors(TRANSFER**4, (17, large))
    assert cap(floors | {TRANSFER: 4, 17: 8}) * abundance(large) < target
    fresh_divisors(TRANSFER**8, (257, 311537, 70569649))
    fresh_divisors(TRANSFER**16, (4365089, 58689313, 38899171806337))
    floors[TRANSFER] = 32

    # Every odd recipient of this successor is 1 modulo 64 by multiplicative
    # order. Its odd part therefore occupies only optional slots, with at
    # least one component exceeding TRANSFER**15.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30
    for base, exponent, divisors in (
        (601, 4, (41, 1591050761)),
        (45757, 4, (176401, 6074713)),
        (45757, 5, (137, 167)),
    ):
        fresh_divisors(base**exponent, divisors)
        assert all(factor_counts(p) == {p: 1} and p % 64 != 1 for p in divisors)
    assert (601**5 + 1) % 7 == (601**7 + 1) % 7 == (45757**6 + 1) % 25 == 0
    fresh_divisors(601**6, (313, 409, 577))
    floors.update({601: 8, 45757: 7})

    maximum = cap(floors) * abundance(TRANSFER**15)
    assert maximum < target
    high = floor(1 / (target / maximum - 1))
    assert high == 72_740_825 < low
    print(f'{PREFIX}: excluded by the incompatible interval [{low}, {high}].')


if __name__ == '__main__':
    verify_stalled_prefix()
