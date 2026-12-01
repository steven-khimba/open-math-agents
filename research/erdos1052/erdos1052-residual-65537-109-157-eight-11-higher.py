"""Raise the exponent floor at 11 from twelve to twenty-six after 109/157."""

from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


RECIPIENTS = {
    12: (7321, 10657, 20113),
    14: (29, 61, 1933, 55527473),
    16: (51329, 447600088289),
    18: (61, 1117, 3138426605161),
    20: (41, 7321, 1120648576818041),
    22: (61, 251857, 2649263870814793),
    24: (17, 97, 241, 1777, 6304673, 1106131489),
}


def certified_large_primes(factor):
    certified = set()
    for value, witness, factors in (
        (447600088289, 3, ((2, 5), (127, 1), (110137817, 1))),
        (3138426605161, 17, ((2, 3), (3, 2), (5, 1), (7, 1), (11, 6), (19, 1), (37, 1))),
        (1120648576818041, 6, ((2, 3), (5, 1), (311, 1), (1033, 1), (87206477, 1))),
        (2649263870814793, 5, ((2, 3), (3, 1), (7, 1), (11, 1), (724573, 1), (1978523, 1))),
    ):
        assert prod(p**e for p, e in factors) == value - 1
        assert pow(witness, value - 1, value) == 1
        for p, _ in factors:
            assert factor(p) == {p: 1}
            assert gcd(pow(witness, (value - 1) // p, value) - 1, value) == 1
        certified.add(value)
    return certified


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    earlier = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11.py'))
    earlier['verify']()
    factor, phase_at = binary['factor_counts'], caps['transfer_phase']
    abundance = earlier['abundance']
    q, prefix = fermat['TRANSFER'], caps['COMMON'] + (157,)
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)
    assert factor(109 + 1) == {2: 1, 5: 1, 11: 1} and factor(157 + 1) == {2: 1, 79: 1}
    assert 79 % 5 == 4 and 79**2 < low
    assert (q % 3, q % 5, q**2 % 5) == (2, 2, 4)
    known = {*prefix, q, 11, 79}
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})

    certified = certified_large_primes(factor)
    large = fermat['verify_phase_two_factor'](factor)
    assert large % 3 == 2 and large**2 % 5 == 4
    assert not {17, large} & known
    phase_two = {17, large}
    phase_four = (4365089, 58689313)
    phase_four_extra = None
    # Phases three and six both have four distinct new recipients.
    # Phase four has at least three, with the quotient coprime to
    # the first two named factors.
    for phase, roots in ((3, (257, 311537, 70569649)), (4, phase_four), (6, (641, 2689, 21377))):
        assert len(set(roots)) == len(roots) and not set(roots) & known
        assert all(factor(r) == {r: 1} for r in roots)
        remainder, residue = divmod(q**(1 << phase) + 1, 2 * prod(roots))
        assert not residue and remainder > 1 and gcd(remainder, 2 * prod(roots) * prod(known)) == 1
        if phase == 4:
            phase_four_extra = remainder
    assert (q**32 + 1) // 2 > q**31

    assert RECIPIENTS.keys() == set(range(12, 26, 2))
    for exponent, roots in RECIPIENTS.items():
        outside = set(roots)
        assert len(outside) == len(roots) and not outside & known
        assert all(p in certified or factor(p) == {p: 1} for p in roots)
        assert (11**exponent + 1) % prod(roots) == 0
        if len(roots) > 5:
            continue
        assert all(phase_at(p) is None for p in roots)

        # Any exponent below ten at 79 consumes too many of the five
        # optional slots once the 11 and 65537 recipients are included.
        for e79, payments in ((4, (41, 433, 1097)), (6, (3121, 3169, 12289)),
                              (8, (17, 97, 6481, 70978049))):
            assert not set(payments) & known and (79**e79 + 1) % prod(payments) == 0
            assert all(factor(p) == {p: 1} and (phase_at(p) is None or p == 17) for p in payments)
            recipients = outside | set(payments)
            assert len(recipients) >= 5 and len(recipients | phase_two) > 5

        saturated = 3 * 5 * 7
        if exponent == 18:
            assert (11**exponent + 1) % 13 == 0
            saturated *= 13
        ranges = []
        for p in roots:
            tail = 1
            while p**tail < 10**22:
                tail += 1
            ranges.append(earlier['power_boxes'](p, tail, low, saturated))
        if len(roots) == 2:
            # At phase four these two plus the three q recipients fill
            # the five optional slots. Their abundance is already too low.
            assert phase_four_extra is not None
            cap = prod(map(abundance, (11**exponent, 79**10, q**16, *phase_four, phase_four_extra)))
            cap *= prod(max(upper for _, upper in boxes) for boxes in ranges)
            assert cap < target

        survivors = []
        for phase in (2, 5):
            free = 5 - len(roots) - (2 if phase == 2 else 1)
            if free < 0:
                continue
            if phase == 2:
                q_upper = abundance(q**4) * abundance(large**4)
                extra_17 = earlier['power_boxes'](17, 16, low, saturated)
            else:
                # One of the at most 5-len(roots) high-phase recipient
                # components is at least this large. The rest can be
                # treated as unconstrained components in the free slots.
                q_upper = abundance(q**32) * abundance(q**(31 // (5 - len(roots))))
                extra_17 = ((1, 1),)
            for boxes in product(*ranges, extra_17):
                lowers, uppers = zip(*boxes)
                upper = target / (abundance(11**exponent) * prod(lowers))
                lower = target / (abundance(11**exponent) * abundance(79**10) * q_upper * prod(uppers))
                assert upper > lower > 1
                if free == 1:
                    assert not earlier['one_values'](lower, upper, low, saturated)
                elif free == 2:
                    for first in earlier['first_values'](lower, upper, low, saturated):
                        assert phase == 5 and exponent == 16 and first == 138577
                        assert lower > abundance(first)
                        second_low = max(first + 1, ceil(1 / (upper / abundance(first) - 1)))
                        second_high = floor(1 / (lower / abundance(first) - 1))
                        survivors.append((second_low, second_high))
        if exponent != 16:
            assert not survivors
            continue
        # Each relaxed pair starts with 138577. This prime supplies 6299
        # and 11. The two fixed optional bases and the huge q recipient
        # leave only the second slot for 6299, which needs even exponent.
        assert factor(138577) == {138577: 1} and factor(138577 + 1) == {2: 1, 11: 1, 6299: 1}
        assert 6299 % 3 == 2 and not {138577, 6299} & (known | outside)
        assert phase_at(138577) is phase_at(6299) is None
        assert sorted(survivors) == [(2_258_799_817, 2_258_799_817), (15_833_240_823, 15_833_240_849)]
        assert all(6299**2 < lo <= hi < 6299**4 for lo, hi in survivors)
    print(f'{prefix}: the exponent at 11 is at least twenty-six in the eight-future case.')


if __name__ == '__main__':
    verify()
