"""Exclude six future components after the direct 65537, 73, 541 or 877 prefix."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541)
CASES = {541: (271, 27357), 877: (439, 1345)}


def verify(sixth=541):
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    suffix = run_path(str(directory / 'erdos1052-residual-65537-suffix-cap.py'))
    band_helpers = run_path(str(directory / 'erdos1052-residual-65537-73-six.py'))
    suffix['verify']()
    q, abundance = suffix['TRANSFER'], suffix['abundance']
    factor, twos = binary['factor_counts'], binary['twos']
    ranges = band_helpers['power_ranges']
    large = fermat['verify_phase_two_factor'](factor)
    second, expected_low = CASES[sixth]
    prefix = (*PREFIX[:5], sixth)
    seed = Counter({q: 1})
    for value in prefix:
        assert factor(value) == {value: 1}
        seed.update({p: e for p, e in factor(value + 1).items() if p != 2})
    assert seed == {q: 1, 3: 1, 7: 1, 37: 1, second: 1}
    assert 17 - sum(twos(w + 1) for w in prefix) == 8
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert low == expected_low
    assert (q % 4, 37 % 4, q % 3) == (1, 1, 2)
    assert twos(second + 1) == (4 if sixth == 541 else 3)
    assert factor(q**2 + 1) == {2: 1, 5: 1, 8681: 1, 49477: 1}
    mandatory = {q, 37, second}
    known = {*prefix, *mandatory}
    assert not {17, large, 8681, 49477} & known
    assert all(p % 4 == 1 for p in (17, large, 8681, 49477))

    # With six components and cost eight, all three mandatory
    # components cost one and at most two optional slots can receive
    # from q. The next two phases each force more than two fresh bases.
    for exponent, factors in (
        (8, (257, 311537, 70569649, 73870129, 407692659264049)),
        (16, (4365089, 58689313, 38899171806337, 731762088686190817,
              7941317009635833532183463618657)),
    ):
        assert 2 * prod(factors) == q**exponent + 1
        for index, value in enumerate(factors):
            assert value > 1 and gcd(value, prod(known)) == 1
            assert gcd(value, prod(factors[:index])) == 1

    def compatible(phase, forced, bands, optional):
        optional_bases = set()
        for value in optional:
            factors = factor(value)
            if len(factors) != 1:
                return False
            [p] = factors
            optional_bases.add(p)
        if len(optional_bases) != len(optional) or optional_bases & (known | forced.keys()):
            return False

        # Inspect the successors of all exactly specified powers.
        # Tails of exponent ranges contribute no forced successors.
        values = [int(1 / (lower - 1)) for lower, upper in bands if lower == upper]
        supplied = seed + Counter(forced)
        used = dict.fromkeys(prefix, 1)
        for value in (*values, *optional):
            [(p, exponent)] = factor(value).items()
            used[p] = exponent
            supplied.update({r: e for r, e in factor(value + 1).items() if r != 2})
        if any(supplied.get(p, 0) > exponent for p, exponent in used.items()):
            return False
        unknown = supplied.keys() - known - forced.keys() - optional_bases
        if phase < 3:
            return not unknown
        return len(unknown) <= 1 and all(p % 64 == 1 for p in unknown)

    def ones(lower, upper, residue, modulus):
        if upper <= 1:
            return ()
        assert upper >= lower > 1
        first = max(low, ceil(1 / (upper - 1)))
        last = floor(1 / (lower - 1))
        return (value for value in range(first + (residue - first) % modulus, last + 1, modulus)
                if (value + 1) % 7)

    def pairs(lower, upper, first_class, second_class):
        if upper <= 1:
            return
        assert upper > lower > 1
        residue, modulus = first_class
        start = max(low, ceil(1 / (upper - 1)))
        end = floor(2 * lower / (lower - 1))
        for value in range(start + (residue - start) % modulus, end + 1, modulus):
            if (value + 1) % 7 == 0:
                continue
            remaining_upper = upper / abundance(value)
            if remaining_upper <= 1:
                continue
            remaining_lower = lower / abundance(value)
            assert remaining_lower > 1
            r, m = second_class
            for second in ones(remaining_lower, remaining_upper, r, m):
                if second > value:
                    yield value, second

    bounds = {p: ranges(p, low, {3, 7}, abundance) for p in (37, second, 17, large, 8681, 49477)}
    count = Counter()
    for phase, left, right, head_return in (
        (1, 8681, 49477, {5: 1}),
        (2, 17, large, {}),
    ):
        supply = {left: 1, right: 1} | head_return
        for bands in product(*(bounds[p] for p in (37, second, left, right))):
            lower_factors, upper_factors = zip(*bands)
            lower = target / (prod(upper_factors) * abundance(q ** (1 << phase)))
            upper = target / prod(lower_factors)
            for value in ones(lower, upper, 7, 48):
                assert not compatible(phase, supply, bands, (value,)), (phase, value)
                count[phase] += 1

    # At high phase one of the eligible recipients exceeds q^15.
    assert all(p % 64 != 1 for p in known - {q})
    assert (q**32 + 1) // 2 > q**30
    for bands in product(bounds[37], bounds[second]):
        lower_factors, upper_factors = zip(*bands)
        lower = target / (prod(upper_factors) * abundance(q**32) * abundance(q**15))
        upper = target / prod(lower_factors)
        for first_class, second_class in (
            ((1, 12), (7, 48)), ((7, 48), (1, 12)), ((19, 24), (19, 24)),
        ):
            for optional in pairs(lower, upper, first_class, second_class):
                assert not compatible(3, {}, bands, optional), optional
                count[3] += 1

    assert count == ({1: 13, 3: 163} if sixth == 541 else {3: 131})

    if sixth == 877:
        # If 439 has odd exponent its cost is three. Its successor
        # forces both 5 (now saturated) and 11. All optional costs are
        # one, with 11 occupying a slot but unable to receive from q.
        assert factor(second + 1) == {2: 3, 5: 1, 11: 1}
        assert second < low and 11 % 4 == 3 and 11 % 64 != 1
        assert {5, 11}.isdisjoint((17, large, 8681, 49477))
        phase_one_conflict = factor(q**2 + 1)[5] + factor(second + 1)[5]
        assert phase_one_conflict == 2

        odd = []
        for exponent in (3, 5):
            value = second**exponent
            if (value + 1) % 7:
                mass = abundance(value)
                odd.append((mass, mass))
        odd.append((Fraction(1), abundance(second**7)))
        odd_bounds = {p: ranges(p, low, {3, 5, 7}, abundance) for p in (11, 17, large)}
        for bands in product(bounds[37], odd, *(odd_bounds[p] for p in (11, 17, large))):
            lower_factors, upper_factors = zip(*bands)
            lower = target / (prod(upper_factors) * abundance(q**4))
            upper = target / prod(lower_factors)
            assert not lower <= 1 <= upper
        for bands in product(bounds[37], odd, odd_bounds[11]):
            lower_factors, upper_factors = zip(*bands)
            lower = target / (prod(upper_factors) * abundance(q**32) * abundance(q**15))
            upper = target / prod(lower_factors)
            assert not tuple(ones(lower, upper, 1, 12))

    print(f'{prefix}: exactly eight components remain, all with cost one ({sum(count.values())} support checks).')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('sixth', type=int, nargs='?', choices=CASES, default=541)
    verify(parser.parse_args().sixth)
