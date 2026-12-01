"""Close the residual prefix (3, 5, 7, 13, 73, 541, 27409, 19256353)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541, 27409, 19256353)
TRANSFER = 65537


def verify_second_stalled_prefix():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).resolve().parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    factor_counts = binary['factor_counts']

    def abundance(value):
        return Fraction(value + 1, value)

    def odd_successors(value):
        return Counter({p: e for p, e in factor_counts(value + 1).items() if p != 2})

    def cap(floors):
        return prod(abundance(p**e) for p, e in floors.items())

    assert 2**16 + 1 == TRANSFER and binary['binary_group'](16, TRANSFER, set()) == set()
    supplied = Counter({TRANSFER: 1})
    for value in PREFIX:
        assert factor_counts(value) == {value: 1}
        supplied.update(odd_successors(value))
    assert supplied == {TRANSFER: 1, 3: 1, 5: 1, 7: 1, 13: 1, 37: 3, 541: 1, 271: 1, 2741: 1}
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == target.denominator % 3 == 1
    assert 17 - sum(binary['twos'](value + 1) for value in PREFIX) == 6
    # The saturation at 3 makes the remaining number of components
    # even. The four named bases leave zero or two optional slots.
    low = ceil(1 / (target - 1))
    assert low == 56_874_569
    required = {37, 271, 2741, TRANSFER}
    known = required | set(PREFIX)
    assert 37**4 < low and 271**3 < low and 2741**2 < low
    assert binary['twos'](271 + 1) == 4  # Too much when at least four bases remain.
    assert 2741 % 3 == TRANSFER % 3 == 2  # Both would oversupply 3 at odd exponents.
    for p in (271, 2741):
        assert len(odd_successors(p**4).keys() - known) > 2
    assert pow(TRANSFER, 2, 5) == 4
    # The transfer exponent is a multiple of four because 5 is saturated.

    # A low power at 37 forces both optional bases. In these cases
    # the six components all have cost one. The relaxed abundance
    # already falls short even with the two exposed bases included.
    floors = {37: 5, 271: 6, 2741: 6, TRANSFER: 4}
    assert binary['twos'](19 + 1) == 2 and 19**6 < low and 1824841 < low
    assert 17 % 3 == 2 and 17**6 < low
    for exponent, extra in (
        (5, {19: 8, 1824841: 2}),
        (7, {19: 8, 2498207293: 1}),
        (8, {17: 8, 103308219233: 1}),
    ):
        assert odd_successors(37**exponent).keys() - known == extra.keys()
        assert cap(floors | {37: exponent} | extra) < target
    assert 37**6 % 5 == 37**10 % 5 == 4
    assert len(odd_successors(37**9).keys() - known) > 2
    floors[37] = 11

    # In the next transfer-exponent phase, the coprime divisors 17
    # and large consume both optional slots. Primality of large
    # is unnecessary: its prime-power component is at least large.
    large = 542584411746660593
    assert TRANSFER**4 + 1 == 2 * 17 * large
    assert gcd(17 * large, prod(known)) == 1 and gcd(17, large) == 1
    assert cap(floors | {17: 8}) * abundance(large) < target
    for exponent, factors in (
        (8, (257, 311537, 70569649, 73870129, 407692659264049)),
        (16, (4365089, 58689313, 38899171806337, 731762088686190817,
              7941317009635833532183463618657)),
    ):
        assert 2 * prod(factors) == TRANSFER**exponent + 1
        for index, value in enumerate(factors):
            assert value > 1 and gcd(value, prod(known)) == 1
            assert gcd(value, prod(factors[:index])) == 1
    floors[TRANSFER] = 32
    assert cap(floors) < target

    # Every odd factor of the transfer successor has order of
    # 2-part at least 64. Its base must be optional, and the two
    # optional powers together exceed transfer^30, so one is huge.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30
    maximum = cap(floors) * abundance(TRANSFER**15)
    assert maximum < target
    high = floor(1 / (target / maximum - 1))
    assert high == 56_874_576
    # Full supplies at 3 and the cost-one condition require the
    # other optional component to be 1 modulo 12.
    assert not any(w % 12 == 1 for w in range(low, high + 1))
    print(f'{PREFIX}: excluded by the interval [{low}, {high}].')


if __name__ == '__main__':
    verify_second_stalled_prefix()
