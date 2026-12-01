"""Close the residual prefix (3, 5, 7, 13, 73, 541, 27889, 1463941)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541, 27889, 1463941)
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
    used = {}
    for value in PREFIX:
        [(prime, exponent)] = factor_counts(value).items()
        assert prime not in used
        used[prime] = exponent
        supplied.update(odd_successors(value))
    assert tuple(used) == (3, 5, 7, 13, 73, 541, 167, 1463941)
    assert supplied == {TRANSFER: 1, 3: 1, 5: 1, 7: 1, 37: 2, 73: 1, 271: 2, 2789: 1}
    assert used[3] == used[5] == used[7] == 1
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == target.denominator % 3 == 1
    assert 17 - sum(binary['twos'](value + 1) for value in PREFIX) == 6
    # The saturation at 3 makes the number of remaining components
    # even. The four named bases leave zero or two optional slots.
    low = ceil(1 / (target - 1))
    assert low == 69_740_141
    required = {37, 271, 2789, TRANSFER}
    known = required | used.keys()
    assert 37**5 < low and 271**3 < low and 2789**2 < low
    assert binary['twos'](271 + 1) == 4  # Too much when at least four bases remain.
    assert 2789 % 3 == TRANSFER % 3 == 2  # Both would oversupply 3 at odd exponents.
    assert pow(TRANSFER, 2, 5) == 4      # The phase e = 2 mod 4 oversupplies 5.
    assert len(odd_successors(271**4).keys() - known) > 2
    assert 37**6 % 5 == 37**10 % 5 == 4

    # Low powers that expose precisely two fresh bases use every
    # optional slot and force all six costs to be one. Even the
    # relaxed abundance at their smallest possible powers falls short.
    floors = {37: 7, 271: 6, 2789: 4, TRANSFER: 4}
    assert odd_successors(2789**4).keys() - known == {39041, 774895481}
    assert 39041 < low
    assert cap(floors | {39041: 2, 774895481: 1}) < target
    floors[2789] = 6
    assert 19**6 < low and binary['twos'](19 + 1) > 1
    assert 17**6 < low and 17 % 3 == 2
    for exponent, extra in (
        (7, {19: 8, 2498207293: 1}),
        (8, {17: 8, 103308219233: 1}),
    ):
        assert odd_successors(37**exponent).keys() - known == extra.keys()
        assert cap(floors | {37: exponent} | extra) < target
    assert len(odd_successors(37**9).keys() - known) > 2
    floors[37] = 11

    # The transfer phase e = 4 mod 8 also exposes two fresh bases.
    # The second prime-power component is at least large because all
    # its factors must use one slot. Primality of large is unnecessary.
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
    assert cap(floors) < target  # Two optional components are necessary.

    # Every odd recipient of 65537's successor has multiplicative
    # order of 2-part at least 64. No known base can be a recipient.
    # So the optional powers together exceed transfer^30, forcing
    # one huge component and sharply bounding the other.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30
    maximum = cap(floors) * abundance(TRANSFER**15)
    assert maximum < target
    high = floor(1 / (target / maximum - 1))
    assert high == 69_740_152
    candidates = [w for w in range(low, high + 1) if w % 12 == 1]
    assert candidates == [69_740_149]
    assert (candidates[0] + 1) % 25 == 0
    print(f'{PREFIX}: excluded by the interval [{low}, {high}] and saturation at 5.')


if __name__ == '__main__':
    verify_stalled_prefix()
