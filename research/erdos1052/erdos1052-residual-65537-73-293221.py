"""Close the residual prefix (3, 5, 7, 13, 73, 541, 30181, 293221)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541, 30181, 293221)
TRANSFER = 65537


def verify_stalled_prefix():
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
    assert supplied == {TRANSFER: 1, 3: 1, 7: 1, 37: 1, 541: 1, 271: 2, 15091: 1}
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == target.denominator % 3 == 2
    assert 17 - sum(binary['twos'](value + 1) for value in PREFIX) == 6
    # The saturation at 3 forces an even number of remaining
    # components. Four compulsory bases leave zero or two optional
    # slots. When there are two, all six costs are one.
    low = ceil(1 / (target - 1))
    assert low == 100_564_803
    required = {37, 271, 15091, TRANSFER}
    known = required | set(PREFIX)
    assert 37**5 < low and 271**3 < low and 15091 < low
    assert binary['twos'](271 + 1) == 4  # Too much when at least four bases remain.
    assert TRANSFER % 3 == 2             # Odd exponents would oversupply 3.
    assert len(odd_successors(271**4).keys() - known) > 2
    assert 37**10 % 25 == 24

    # These low powers at 37 expose both optional bases. Their
    # minimum possible powers give too little abundance.
    floors = {37: 6, 271: 6, 15091: 2, TRANSFER: 2}
    assert 137 % 3 == 2 and 137**2 < low and 144061 < low
    assert 19**6 < low and binary['twos'](19 + 1) > 1
    assert 17**6 < low and 17 % 3 == 2
    for exponent, extra in (
        (6, {137: 4, 144061: 2}),
        (7, {19: 8, 2498207293: 1}),
        (8, {17: 8, 103308219233: 1}),
    ):
        assert odd_successors(37**exponent).keys() - known == extra.keys()
        assert cap(floors | {37: exponent} | extra) < target
    assert len(odd_successors(37**9).keys() - known) > 2
    floors[37] = 11

    assert odd_successors(TRANSFER**2).keys() - known == {8681, 49477}
    assert 8681**2 < low and 8681 % 3 == 2 and 49477 < low
    assert cap(floors | {8681: 4, 49477: 2}) < target
    floors[TRANSFER] = 4

    large = 542584411746660593
    assert TRANSFER**4 + 1 == 2 * 17 * large
    assert gcd(17 * large, prod(known)) == 1 and gcd(17, large) == 1
    # With one optional slot taken by 17, all factors of large
    # must occur at the same prime-power component of size >= large.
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
    assert cap(floors) < target  # Two optional components are necessary.

    # Every odd recipient of 65537's successor has multiplicative
    # order of exact power-of-two part divisible by 64. No known
    # base qualifies. The two optional powers together therefore
    # exceed transfer^30, forcing one above transfer^15.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30

    # The square at 15091 forces a new base that cannot receive
    # 65537's successor. It is below the increased abundance
    # floor, so it repeats, and the resulting upper bound is too low.
    receiver = 113869141
    assert odd_successors(15091**2) == {receiver: 1} and receiver not in known
    assert receiver % 64 != 1
    after_square = target / abundance(15091**2)
    assert receiver < ceil(1 / (after_square - 1))
    remaining_floors = {p: exponent for p, exponent in floors.items() if p != 15091}
    assert cap(remaining_floors | {receiver: 2}) * abundance(TRANSFER**15) < after_square
    assert binary['twos'](15091 + 1) == 2
    floors[15091] = 4

    maximum = cap(floors) * abundance(TRANSFER**15)
    assert maximum < target
    high = floor(1 / (target / maximum - 1))
    assert high == 100_564_827
    options = [w for w in range(low, high + 1) if w % 12 == 1]
    assert options == [100564813, 100564825]
    assert (options[0] + 1) % 7 == 0
    assert factor_counts(options[1]) == {5: 2, 4022593: 1}
    print(f'{PREFIX}: excluded by the interval [{low}, {high}].')


if __name__ == '__main__':
    verify_stalled_prefix()
