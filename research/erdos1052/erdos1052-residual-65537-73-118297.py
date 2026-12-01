"""Close the residual prefix (3, 5, 7, 13, 73, 541, 35593, 118297)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541, 35593, 118297)
TRANSFER = 65537


def verify_stalled_prefix():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    binary = run_path(str(Path(__file__).with_name('erdos1052-small-binary-transfer.py')))
    factor = binary['factor_counts']
    twos = binary['twos']

    def abundance(value):
        return Fraction(value + 1, value)

    def cap(floors):
        return prod(abundance(prime ** exponent) for prime, exponent in floors.items())

    supplied = Counter({TRANSFER: 1})
    used = {}
    for value in PREFIX:
        [(prime, exponent)] = factor(value).items()
        assert prime not in used
        used[prime] = exponent
        supplied.update({p: e for p, e in factor(value + 1).items() if p != 2})

    assert 2**16 + 1 == TRANSFER and binary['binary_group'](16, TRANSFER, set()) == set()
    assert supplied == {TRANSFER: 1, 3: 1, 7: 1, 13: 1, 37: 3, 271: 1, 59149: 1}
    assert all(used[p] == supplied[p] == 1 for p in (3, 7, 13))
    assert used[5] == 1
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == target.denominator % 3 == 2
    assert 17 - sum(twos(value + 1) for value in PREFIX) == 6
    # Saturation at 3 forces every successor to be 2 modulo 3.
    # Four compulsory bases leave zero or two optional slots.
    known = used.keys() | {37, 271, 59149, TRANSFER}
    low = ceil(1 / (target - 1))
    assert low == 202_716_135

    def fresh_divisors(value, divisors):
        assert (value + 1) % (2 * prod(divisors)) == 0
        for index, divisor in enumerate(divisors):
            assert divisor > 1 and gcd(divisor, prod(known)) == 1
            assert gcd(divisor, prod(divisors[:index])) == 1

    assert 37**5 < low and 271**3 < low and 59149 < low and TRANSFER < low
    assert (37**6 + 1) % 13 == (271**6 + 1) % 13 == 0
    assert (37**10 + 1) % 25 == 0
    assert TRANSFER % 3 == 2
    assert twos(271 + 1) == 4  # At least three other compulsory bases remain.
    fresh_divisors(271**4, (241, 2609, 4289))
    floors = {37: 7, 271: 8, 59149: 2, TRANSFER: 2}

    # With all six slots filled, every component has cost one.
    for exponent, small, large in ((7, 19, 2498207293), (8, 17, 103308219233)):
        assert factor(small) == {small: 1} and small**6 < low
        assert small % 3 == 2 or twos(small + 1) > 1
        fresh_divisors(37**exponent, (small, large))
        assert cap(floors | {37: exponent, small: 8}) * abundance(large) < target
    fresh_divisors(37**9, (19, 43, 199))
    floors[37] = 11

    # For even e, the successor of TRANSFER**e contains the successor
    # of TRANSFER**(2**v_2(e)).
    assert TRANSFER**2 + 1 == 2 * 5 * 8681 * 49477
    assert all(factor(p) == {p: 1} and p not in known for p in (8681, 49477))
    assert 8681**2 < low and 8681 % 3 == 2 and 49477 < low
    assert cap(floors | {8681: 4, 49477: 2}) < target
    large = 542584411746660593
    assert TRANSFER**4 + 1 == 2 * 17 * large
    fresh_divisors(TRANSFER**4, (17, large))
    assert cap(floors | {TRANSFER: 4, 17: 8}) * abundance(large) < target
    fresh_divisors(TRANSFER**8, (257, 311537, 70569649))
    fresh_divisors(TRANSFER**16, (4365089, 58689313, 38899171806337))
    floors[TRANSFER] = 32

    # The odd part of this successor occupies only optional slots, since
    # multiplicative order forces every odd recipient to be 1 modulo 64.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30
    recipients = (1901, 920201)
    fresh_divisors(59149**2, recipients)
    assert all(factor(p) == {p: 1} and p % 64 != 1 for p in recipients)
    assert (59149**3 + 1) % 7 == (59149**5 + 1) % 7 == 0
    fresh_divisors(59149**4, (41, 4937, 30235186163353))
    floors[59149] = 6

    maximum = cap(floors) * abundance(TRANSFER**15)
    assert maximum < target
    high = floor(1 / (target / maximum - 1))
    assert high == 202_716_134 < low
    print(f'{PREFIX}: excluded by the incompatible interval [{low}, {high}].')


if __name__ == '__main__':
    verify_stalled_prefix()
