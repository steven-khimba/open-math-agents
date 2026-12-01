"""Exclude six future components in the direct 65537, 73 continuations."""

from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73)
FLOORS = {613: (307, 3948), 673: (337, 2510), 709: (71, 2110)}


def power_ranges(base, low, saturated, abundance):
    ranges = []
    exponent = 1
    while (value := base**exponent) < 10**14:
        if value >= low and value % 12 == 1 and all((value + 1) % p for p in saturated):
            mass = abundance(value)
            ranges.append((mass, mass))
        exponent += 1
    return (*ranges, (Fraction(1), abundance(base**exponent)))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    suffix = run_path(str(directory / 'erdos1052-residual-65537-suffix-cap.py'))
    suffix['verify']()
    q, abundance = suffix['TRANSFER'], suffix['abundance']
    factor, twos = binary['factor_counts'], binary['twos']
    large = fermat['verify_phase_two_factor'](factor)
    assert factor(q**2 + 1) == {2: 1, 5: 1, 8681: 1, 49477: 1}
    assert factor(2509) == {13: 1, 193: 1}
    assert 307 % 7 == 6 and 71 % 3 == 2 and 337 % 4 == 1
    assert q % 3 == 2 and q % 4 == 37 % 4 == 1

    for sixth, (required, low) in FLOORS.items():
        prefix = (*PREFIX, sixth)
        saturated = {3, 7, 5} if sixth == 709 else {3, 7}
        expected = {2: 1, required: 1}
        if sixth == 709:
            expected[5] = 1
        assert factor(sixth) == {sixth: 1} and factor(sixth + 1) == expected
        assert 17 - sum(twos(w + 1) for w in prefix) == 8
        target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
        assert ceil(1 / (target - 1)) == low - (sixth == 673)
        known = {*prefix, q, 37, required}

        # Once the simple 3 and 7 are full, all three mandatory
        # components cost one. If six components remain, the three
        # optional components have costs (1,1,3) or (1,2,2).
        # An odd recipient of q's successor has base 1 mod 4, so
        # at most two of the optional slots can receive from q.
        assert not {17, large, 8681, 49477} & known
        assert all(p % 4 == 1 for p in (17, large, 8681, 49477))
        for exponent, factors in (
            (8, (257, 311537, 70569649, 73870129, 407692659264049)),
            (16, (4365089, 58689313, 38899171806337, 731762088686190817,
                  7941317009635833532183463618657)),
        ):
            assert 2 * prod(factors) == q**exponent + 1
            for index, value in enumerate(factors):
                assert value > 1 and gcd(value, prod(known)) == 1
                assert gcd(value, prod(factors[:index])) == 1

        # In a low phase both eligible slots are forced. Over the
        # compatible abundance bands the last component cannot have
        # dyadic cost three. At 709, q's phase one also oversupplies 5.
        ranges = {p: power_ranges(p, low, saturated, abundance)
                  for p in (37, required, 17, large, 8681, 49477)}
        low_phases = [(4, 17, large)] if sixth == 709 else [(2, 8681, 49477), (4, 17, large)]
        count = 0
        for exponent, left, right in low_phases:
            for bands in product(ranges[37], ranges[required], ranges[left], ranges[right]):
                lower_factors, upper_factors = zip(*bands)
                lower = target / (prod(upper_factors) * abundance(q**exponent))
                upper = target / prod(lower_factors)
                assert upper >= lower > 1
                start = max(low, ceil(1 / (upper - 1)))
                end = floor(1 / (lower - 1))
                assert not any(all((value + 1) % p for p in saturated)
                               for value in range(start + (7 - start) % 48, end + 1, 48))
                count += 1

        # At high phase all recipients are 1 mod 64. No known base
        # qualifies, so one of at most two recipients exceeds q^15.
        assert all(p % 64 != 1 for p in known - {q})
        assert (q**32 + 1) // 2 > q**30
        for bands in product(ranges[37], ranges[required]):
            lower_factors, upper_factors = zip(*bands)
            lower = target / (prod(upper_factors) * abundance(q**32) * abundance(q**15))
            upper = target / prod(lower_factors)
            assert upper > lower > 1
            for first, second in (((1, 12), (7, 48)), ((7, 48), (1, 12)), ((19, 24), (19, 24))):
                assert not suffix['ordered_pair_exists'](lower, upper, low, first, second)
            count += 1
        print(f'{prefix}: exactly eight components remain, all with cost one ({count:,} abundance ranges).')


if __name__ == '__main__':
    verify()
