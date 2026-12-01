"""Close the residual prefix (3, 5, 7, 13, 73, 541, 29473, 383161)."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541, 29473, 383161)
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
    assert tuple(used) == (3, 5, 7, 13, 73, 541, 29473, 619)
    assert supplied == {TRANSFER: 1, 3: 1, 7: 1, 13: 1, 37: 1, 271: 1, 14737: 2}
    assert used[3] == used[5] == used[7] == used[13] == 1
    target = Fraction(131072, TRANSFER) / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == target.denominator % 3 == 2
    assert 17 - sum(binary['twos'](value + 1) for value in PREFIX) == 6
    # Saturation at 3 forces an even number of remaining components.
    # Four compulsory bases leave zero or two optional slots.
    low = ceil(1 / (target - 1))
    assert low == 68_656_166
    required = {37, 271, 14737, TRANSFER}
    known = required | used.keys()
    assert 37**4 < low and 271**3 < low
    assert binary['twos'](271 + 1) == 4  # Too much when at least four bases remain.
    assert TRANSFER % 3 == 2             # Odd exponents would oversupply 3.
    assert len(odd_successors(271**4).keys() - known) > 2
    assert 14737**2 % 13 == 12
    assert len(odd_successors(14737**3).keys() - known) > 2
    assert 37**6 % 13 == 12 and 37**10 % 25 == 24

    # Every two-base case fixes both optional bases and forces all
    # six costs to be one. If 37^5 occurs, its two new bases are
    # disjoint from the two required by the 65537 phase e = 2 mod 4.
    floors = {37: 5, 271: 6, 14737: 4, TRANSFER: 2}
    phase_two = {8681, 49477}
    assert odd_successors(TRANSFER**2).keys() - known == phase_two
    assert odd_successors(37**5).keys() - known == {19, 1824841}
    assert not phase_two & {19, 1824841}
    assert 19**6 < low and binary['twos'](19 + 1) > 1 and 1824841 < low
    assert 17**6 < low and 17 % 3 == 2
    for exponent, extra in (
        (5, {19: 8, 1824841: 2, TRANSFER: 4}),
        (7, {19: 8, 2498207293: 1}),
        (8, {17: 8, 103308219233: 1}),
    ):
        assert odd_successors(37**exponent).keys() - known == extra.keys() - {TRANSFER}
        assert cap(floors | {37: exponent} | extra) < target
    assert len(odd_successors(37**9).keys() - known) > 2
    floors[37] = 11

    assert 8681 < low and 8681 % 3 == 2 and 49477 < low
    assert odd_successors(8681**2).keys() - known - phase_two
    assert cap(floors | {8681: 4, 49477: 2}) < target
    floors[TRANSFER] = 4

    large = 542584411746660593
    assert TRANSFER**4 + 1 == 2 * 17 * large
    assert gcd(17 * large, prod(known)) == 1 and gcd(17, large) == 1
    # Either the remaining large divisor occupies one prime-power
    # component of size at least large, or the branch needs too many slots.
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

    # Every odd recipient of 65537's successor has multiplicative
    # order of exact power-of-two part divisible by 64. No known
    # base qualifies. The two optional powers together therefore
    # exceed transfer^30, forcing one above transfer^15.
    assert all(p % 64 != 1 for p in known - {TRANSFER})
    assert TRANSFER**32 + 1 > 2 * TRANSFER**30
    maximum = cap(floors) * abundance(TRANSFER**15)
    assert maximum < target
    high = floor(1 / (target / maximum - 1))
    assert high == 68_656_177
    options = [w for w in range(low, high + 1) if w % 12 == 1]
    assert options == [68_656_177]
    assert factor_counts(options[0]) == {19: 1, 317: 1, 11399: 1}
    print(f'{PREFIX}: excluded by the interval [{low}, {high}].')


if __name__ == '__main__':
    verify_stalled_prefix()
