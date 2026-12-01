"""Verify the residual frontier for the direct binary transfer 65537."""

from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


TRANSFER = 65537
PREFIX = (3, 5, 7, 13)
NARROW_PREFIX = (*PREFIX, 109, 157, 138577)


def abundance(value):
    return Fraction(value + 1, value)


def remaining_count_parity(remaining, used, supplied):
    if used.get(3, -1) != supplied.get(3, 0):
        return None
    # Once the component at 3 is supplied in full, each future component
    # is 1 modulo 3 and contributes -1 modulo 3 to the remaining target.
    assert remaining.numerator % 3 and remaining.denominator % 3
    return int(remaining.numerator % 3 != remaining.denominator % 3)


def verify_low_phases(prefixes, factor, target, low, floors, support):
    """Exclude four dyadic exponent phases at the narrow 109 branch."""
    # Exact primality certificates for the large factor of 65537^4+1
    # and its predecessor chain, in dependency order.
    large = 542_584_411_746_660_593
    witnesses = (
        (30341, 2, ((2, 2), (5, 1), (37, 1), (41, 1))),
        (70621, 6, ((2, 2), (3, 1), (5, 1), (11, 1), (107, 1))),
        (1274323, 2, ((2, 1), (3, 1), (7, 1), (30341, 1))),
        (149389981207781, 10, ((2, 2), (5, 1), (83, 1), (70621, 1), (1274323, 1))),
        (large, 3, ((2, 4), (227, 1), (149389981207781, 1))),
    )
    certified = set()
    for n, witness, factors in witnesses:
        assert prod(p**e for p, e in factors) == n - 1
        assert pow(witness, n - 1, n) == 1
        for p, _ in factors:
            assert p in certified or factor(p) == {p: 1}
            assert gcd(pow(witness, (n - 1) // p, n) - 1, n) == 1
        certified.add(n)

    # At phase two, the two added bases leave only one optional slot.
    # The base 17 is below the lower bound and has an even exponent.
    assert TRANSFER**4 + 1 == 2 * 17 * large
    assert 17 % 3 == 2 and 17**6 < low < 17**8
    assert not {17, large} & set(support)
    larger_floors = floors | {17: 17**8, large: large}
    bound = prod(map(abundance, larger_floors.values()))
    assert bound < target
    high = floor(1 / (target / bound - 1))
    assert high == 3_895_739_378
    larger_support = support | {17: None, large: None}
    choices = prefixes['smooth_choices'](sorted(larger_support.items()), low, high, 1)
    candidates = tuple(sorted(
        value for value in choices
        if all(value % p and (value + 1) % p for p in (3, 5, 7)) and len(factor(value)) == 1
    ))
    assert candidates == (3_173_296_873,)
    short_target = target / abundance(candidates[0])
    other_bound = prod(abundance(value) for p, value in larger_floors.items() if p != 17)
    assert short_target > other_bound
    interval = (ceil(1 / (short_target - 1)), floor(1 / (short_target / other_bound - 1)))
    assert interval == (7_838_014_479, 11_776_535_105)
    assert 17**8 < interval[0] <= interval[1] < 17**9

    # At phases three and six four distinct new factors cannot fit.
    for phase, new_bases in (
        (3, (257, 311537, 70569649, 73870129)),
        (6, (641, 2689, 21377, 6700417)),
    ):
        assert len(set(new_bases)) == 4 and not set(new_bases) & set(support)
        for p in new_bases:
            assert factor(p) == {p: 1} and pow(TRANSFER, 1 << phase, p) == p - 1

    # At phase four two known factors take two of the three slots.
    # The remaining quotient must be supported on a single new base,
    # and that component has value at least the whole quotient.
    first, second = 4_365_089, 58_689_313
    for p in (first, second):
        assert factor(p) == {p: 1} and p < low and p not in support
    quotient, remainder = divmod(TRANSFER**16 + 1, 2 * first * second)
    assert not remainder and quotient > 1
    assert gcd(quotient, 2 * 3 * 5 * 7 * first * second * prod(support)) == 1
    phase_four = [*floors.values(), first**2, second**2, quotient]
    assert prod(map(abundance, phase_four)) < target
    print(f'{NARROW_PREFIX}: the repeated exponent at 65537 avoids dyadic phases 2, 3, 4, and 6.')


def verify_short_continuation(prefixes, binary, target):
    """Exclude the five-component continuation at the narrow 109 branch."""
    factor = binary['factor_counts']
    twos = binary['twos']
    supplied = {TRANSFER: 1}
    for value in NARROW_PREFIX:
        assert factor(value) == {value: 1}
        for prime, exponent in factor(value + 1).items():
            if prime != 2:
                supplied[prime] = supplied.get(prime, 0) + exponent
    assert supplied == {TRANSFER: 1, 3: 1, 5: 1, 7: 1, 11: 2, 79: 1, 6299: 1}
    assert 17 - sum(twos(value + 1) for value in NARROW_PREFIX) == 7
    target /= prod(map(abundance, NARROW_PREFIX))
    assert remaining_count_parity(target, {3: 1}, supplied) == 1
    low = ceil(1 / (target - 1))
    assert low == 2_258_799_706

    # All four forced primes are below low and therefore repeat. The
    # full supplies at 3 and 5 force their exponents to be even, and at
    # 65537 the prohibition modulo 5 also forces a multiple of four.
    assert (TRANSFER % 3, 11 % 3, 6299 % 3, 79 % 5, TRANSFER % 5) == (2, 2, 2, 4, 2)
    assert pow(TRANSFER, 2, 5) == 4
    minimum_exponents = {TRANSFER: 4, 11: 2, 79: 2, 6299: 2}
    floors = {}
    for p, exponent in minimum_exponents.items():
        while p**exponent < low:
            exponent += 2
        floors[p] = p**exponent
    assert floors == {TRANSFER: TRANSFER**4, 11: 11**10, 79: 79**6, 6299: 6299**4}
    bound = prod(map(abundance, floors.values()))
    assert bound < target
    high = floor(1 / (target / bound - 1))
    assert high == 2_499_723_201

    # Each forced component costs one. With five components, the only
    # optional one costs three and all odd successor bases are known.
    # It cannot supply any further 3, 5 or 7, or its own base.
    support = {p: None for p in floors}
    support.update({p: 1 for p in (13, 109, 157, 138577)})
    choices = prefixes['smooth_choices'](sorted(support.items()), low, high, 3)
    candidates = tuple(sorted(value for value in choices if twos(value + 1) == 3))
    assert candidates == (2_262_685_255, 2_368_849_911)
    assert all(value % 3 == 0 or value % 5 == 0 for value in candidates)
    print(f'{NARROW_PREFIX}: a continuation would use seven components of cost one.')
    verify_low_phases(prefixes, factor, target, low, floors, support)


def verify():
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    gaps = run_path(str(directory / 'erdos1052-one-return-layer-gaps.py'))
    prefixes = run_path(str(directory / 'erdos1052-residual-4033-prefix.py'))
    cost = 17
    minimum_exponents = {TRANSFER: 2}
    target = Fraction(1 << cost, TRANSFER)

    assert TRANSFER == (1 << 16) + 1
    assert binary['factor_counts'](TRANSFER) == {TRANSFER: 1}
    assert binary['binary_group'](16, TRANSFER, set()) == set()

    # If both 3 and 5 are absent as simple components, the abundance
    # bound allows all remaining bases, including repeated 3 and 5.
    assert binary['upper_abundance'](
        cost, minimum_exponents, set(), set(), lambda p: p < 7,
    ) < target

    residual = {
        'TARGET': target,
        'COST': cost,
        'RESERVED': set(),
        'SMALL_SIMPLE_LIMIT': 0,
        'twos': binary['twos'],
        'avoids_reserved': lambda value: True,
    }

    def replay(starts, *args, count_parity=remaining_count_parity, **bounds):
        return prefixes['verify_prefixes'](
            starts, residual, gaps['primes_below'], binary['factor_counts'], *args,
            minimum_exponents=minimum_exponents, minimum_repeated=1,
            count_parity=count_parity, **bounds,
        )

    small_bounds = {
        'segment_limit': 10**7, 'factor_limit': 10**10,
        'count_parity': lambda *context: None,
    }
    fourths = replay((3, 5), 100_000, prefix_length=4, **small_bounds)
    assert fourths == {3: (PREFIX,)}
    fifths = replay((PREFIX,), 100_000, prefix_length=5, **small_bounds)
    assert fifths == {PREFIX: tuple((*PREFIX, p) for p in (67, 73, 109))}, fifths
    assert not replay(((*PREFIX, 67),), 1_000_000, segment_limit=10**8, factor_limit=10**12)
    print(f'{PREFIX}: the fifth component is 73 or 109.')
    verify_short_continuation(prefixes, binary, target)


if __name__ == '__main__':
    verify()
