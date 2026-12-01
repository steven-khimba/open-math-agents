"""Exclude six future components after the direct 65537, 73, 577 prefix."""

from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 577)


def power_ranges(base, first, tail, step, abundance):
    seen = []
    for exponent in range(first, tail, step):
        value = abundance(base**exponent)
        seen.append((value, value))
    return (*seen, (Fraction(1), abundance(base**tail)))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    suffix = run_path(str(directory / 'erdos1052-residual-65537-suffix-cap.py'))
    suffix['verify']()
    q, abundance = suffix['TRANSFER'], suffix['abundance']
    factor, twos, phase_at = binary['factor_counts'], binary['twos'], caps['transfer_phase']
    assert factor(577) == {577: 1}
    assert factor(73 + 1) == {2: 1, 37: 1}
    assert factor(577 + 1) == {2: 1, 17: 2}
    assert 17 - sum(twos(w + 1) for w in PREFIX) == 8
    target = Fraction(1 << 17, q) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    assert low == 6593 and max(37**2, 17**3) < low
    assert (q % 3, 17 % 3, 8681 % 3) == (2, 2, 2)
    assert q % 4 == 37 % 4 == 17 % 4 == 1
    known = {*PREFIX, q, 37, 17}
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q, 17}) and phase_at(17) == 2

    # With six components and cost eight, one of the three optional
    # components must have a base 3 modulo 4. At most two optional
    # components can receive from the even power of q.
    for phase, roots in ((3, (257, 311537, 70569649)), (6, (641, 2689, 21377))):
        assert len(set(roots)) == 3 and not set(roots) & known
        assert all(factor(r) == {r: 1} and pow(q, 1 << phase, r) == r - 1 for r in roots)
    roots = (4365089, 58689313)
    residual, remainder = divmod(q**16 + 1, 2 * prod(roots))
    assert all(factor(r) == {r: 1} and r not in known for r in roots)
    assert not remainder and residual > 1 and gcd(residual, 2 * prod(roots) * prod(known)) == 1

    assert factor(q**2 + 1) == {2: 1, 5: 1, 8681: 1, 49477: 1}
    assert not {8681, 49477} & known
    assert 8681 % 4 == 49477 % 4 == 1
    large = fermat['verify_phase_two_factor'](factor)
    assert large % 3 == 2 and large not in known
    # In phase two the already forced 17 receives one factor. At high
    # phase every cyclotomic factor goes to the two eligible optional
    # bases, so at least one recipient exceeds q^15.
    assert (q**32 + 1) // 2 > (q**15)**2

    ranges_37 = power_ranges(37, 3, 14, 1, abundance)
    ranges_17 = power_ranges(17, 4, 18, 2, abundance)
    ranges_8681 = power_ranges(8681, 2, 6, 2, abundance)
    ranges_49477 = power_ranges(49477, 1, 5, 1, abundance)
    count = 0
    for p37, p17, p8681, p49477 in product(ranges_37, ranges_17, ranges_8681, ranges_49477):
        lower_factors, upper_factors = zip(p37, p17, p8681, p49477)
        lower = target / (prod(upper_factors) * abundance(q**2))
        upper = target / prod(lower_factors)
        assert upper > lower > 1
        start = max(low, ceil(1 / (upper - 1)))
        end = floor(1 / (lower - 1))
        # The sole optional component left over has cost three.
        assert all((w + 1) % 7 == 0 for w in range(start + (7 - start) % 48, end + 1, 48))
        count += 1

    pair_exists = suffix['ordered_pair_exists']
    for q_floor, recipient in ((q**4, large**2), (q**32, q**15)):
        for p37, p17 in product(ranges_37, ranges_17):
            lower_factors, upper_factors = zip(p37, p17)
            lower = target / (prod(upper_factors) * abundance(q_floor) * abundance(recipient))
            upper = target / prod(lower_factors)
            assert upper > lower > 1
            # The last pair has total cost four. All future values are 1 mod 3.
            for first, second in (((1, 12), (7, 48)), ((7, 48), (1, 12)), ((19, 24), (19, 24))):
                assert not pair_exists(lower, upper, low, first, second)
            count += 1
    assert count == len(ranges_37) * len(ranges_17) * (len(ranges_8681) * len(ranges_49477) + 2)
    print(f'{PREFIX}: exactly eight components remain, all with cost one ({count:,} abundance ranges).')


if __name__ == '__main__':
    verify()
