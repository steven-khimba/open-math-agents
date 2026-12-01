"""Raise the exponent floor at 79 to forty-two after the 109/157 prefix."""

from fractions import Fraction
from itertools import product
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path


RECIPIENTS = {
    4: (41, 433, 1097),
    6: (3121, 3169, 12289),
    8: (17, 97, 6481, 70978049),
    10: (1601, 3121, 152641, 6207041),
    12: (41, 433, 1097, 4729, 88681),
    14: (29, 3121),
    16: (1021793, 1126264880017822513862177),
    18: (37, 73, 1621, 3121, 3169),
    20: (41, 241, 433, 1097, 282258521),
    22: (89, 3121, 261581, 60623993),
    24: (17, 97, 6481, 25279249, 70978049),
    26: (53, 3121, 3329, 23609, 14544713),
    28: (41, 433, 1097, 2297),
    30: (61, 1601, 3121, 3169, 152641),
    32: (449, 240257),
    34: (2789, 3121),
    36: (41, 433, 937, 1097, 4729),
    38: (3121, 7257729821),
    40: (17, 97, 4721, 6481, 70978049),
}


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    earlier = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11.py'))
    higher = run_path(str(directory / 'erdos1052-residual-65537-109-157-eight-11-higher.py'))
    six_bounds = run_path(str(directory / 'erdos1052-residual-65537-109-157-six-bounds.py'))
    higher['verify']()
    factor, phase_at = binary['factor_counts'], caps['transfer_phase']
    abundance = earlier['abundance']
    q, prefix = fermat['TRANSFER'], caps['COMMON'] + (157,)
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)
    assert factor(157 + 1) == {2: 1, 79: 1}
    assert 79 % 5 == 4 and 79**2 < low
    known = {*prefix, q, 11, 79}
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})

    certified = six_bounds['verify_large_79_factor'](factor)
    large = fermat['verify_phase_two_factor'](factor)
    assert large % 3 == 2 and large**2 % 5 == 4
    assert not {17, large} & known
    phase_two = {17, large}
    phase_four = (4365089, 58689313)
    phase_four_extra = None
    for phase, roots in ((3, (257, 311537, 70569649)), (4, phase_four), (6, (641, 2689, 21377))):
        assert len(set(roots)) == len(roots) and not set(roots) & known
        assert all(factor(r) == {r: 1} for r in roots)
        remainder, residue = divmod(q**(1 << phase) + 1, 2 * prod(roots))
        assert not residue and remainder > 1 and gcd(remainder, 2 * prod(roots) * prod(known)) == 1
        if phase == 4:
            phase_four_extra = remainder
    assert (q**32 + 1) // 2 > q**31

    saturated = 3 * 5 * 7
    assert RECIPIENTS.keys() == set(range(4, 42, 2))
    for exponent, roots in RECIPIENTS.items():
        outside = set(roots)
        assert len(outside) == len(roots) and not outside & known
        assert all(p in certified or factor(p) == {p: 1} for p in roots)
        assert (79**exponent + 1) % prod(roots) == 0
        assert all(phase_at(p) is None or p == 17 for p in roots)
        if len(roots) == 5:
            # At phase two a recipient distinct from all five is
            # needed. At every other phase none of the five can share.
            assert len(outside | phase_two) > 5
            continue

        ranges = []
        for p in roots:
            tail = 1
            while p**tail < 10**22:
                tail += 1
            ranges.append(earlier['power_boxes'](p, tail, low, saturated))
        # Phases three and six need four disjoint optional recipients.
        # Phase four can fit only with two fixed recipients from 79.
        if len(roots) == 2:
            assert phase_four_extra is not None
            cap = prod(map(abundance, (79**exponent, 11**26, q**16, *phase_four, phase_four_extra)))
            cap *= prod(max(upper for _, upper in boxes) for boxes in ranges)
            assert cap < target

        for phase in (2, 5):
            phase_two_slots = len(phase_two - outside)
            free = 5 - len(roots) - (phase_two_slots if phase == 2 else 1)
            if free < 0:
                continue
            if phase == 2:
                q_upper = abundance(q**4) * abundance(large**4)
                extra_17 = earlier['power_boxes'](17, 16, low, saturated) if 17 not in outside else ((1, 1),)
            else:
                q_upper = abundance(q**32) * abundance(q**(31 // (5 - len(roots))))
                extra_17 = ((1, 1),)
            for boxes in product(*ranges, extra_17):
                lowers, uppers = zip(*boxes)
                upper = target / (abundance(79**exponent) * prod(lowers))
                lower = target / (abundance(79**exponent) * abundance(11**26) * q_upper * prod(uppers))
                assert upper > lower > 1
                if free == 1:
                    assert not earlier['one_values'](lower, upper, low, saturated)
                elif free == 2:
                    assert not earlier['first_values'](lower, upper, low, saturated)
    print(f'{prefix}: the exponent at 79 is at least forty-two in the eight-future case.')


if __name__ == '__main__':
    verify()
