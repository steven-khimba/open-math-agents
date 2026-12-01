"""Exclude exponents six, eight and ten at 11 after 3, 5, 7, 13, 109, 157."""

from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


def abundance(value):
    return Fraction(value + 1, value)


def power_boxes(base, tail, low, saturated):
    """Abundance ranges for the admissible lower exponents and the high tail."""
    boxes = []
    for exponent in range(1, tail):
        value = base**exponent
        if value >= low and value % 12 == 1 and gcd(value + 1, saturated) == 1:
            boxes.append((abundance(value), abundance(value)))
    boxes.append((Fraction(1), abundance(base**tail)))
    return boxes


def one_values(lower, upper, low, saturated):
    start = max(low, ceil(1 / (upper - 1)))
    end = floor(1 / (lower - 1))
    return [w for w in range(start + (1 - start) % 12, end + 1, 12) if gcd(w + 1, saturated) == 1]


def first_values(lower, upper, low, saturated):
    """Possible first values in two ordered, relaxed integer components."""
    start = max(low, ceil(1 / (upper - 1)))
    # If the first value is x, then 1 - 1/alpha(x)^2 < 2/x.
    end = floor(2 * lower / (lower - 1))
    values = []
    for first in range(start + (1 - start) % 12, end + 1, 12):
        if gcd(first + 1, saturated) != 1:
            continue
        upper_second = upper / abundance(first)
        if upper_second <= 1:
            continue
        second = max(first + 1, ceil(1 / (upper_second - 1)))
        second += (1 - second) % 12
        lower_second = lower / abundance(first)
        if lower_second <= 1 or abundance(second) >= lower_second:
            values.append(first)
    return values


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    caps = run_path(str(directory / 'erdos1052-residual-65537-109-caps.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    scc = run_path(str(directory / 'erdos1052-residual-65537-109-157-scc.py'))
    six = run_path(str(directory / 'erdos1052-residual-65537-109-157-six.py'))
    scc['verify']()
    six['verify']()
    q, prefix = fermat['TRANSFER'], caps['COMMON'] + (157,)
    factor, twos, phase_at = binary['factor_counts'], binary['twos'], caps['transfer_phase']
    target = Fraction(1 << 17, q) / prod(map(abundance, prefix))
    low = ceil(1 / (target - 1))
    assert (target, low) == (Fraction(56_952_064, 56_951_653), 138569)
    assert 17 - sum(twos(value + 1) for value in prefix) == 8
    # With exactly eight future components, every one has unit cost. They
    # are all 1 modulo 12 by saturation at 3. Bases 5 and 7 are saturated too.
    assert factor(5 + 1) == {2: 1, 3: 1} and factor(109 + 1) == {2: 1, 5: 1, 11: 1}
    assert factor(13 + 1) == {2: 1, 7: 1} and factor(157 + 1) == {2: 1, 79: 1}
    assert (q % 3, q % 5, q**2 % 5, 11 % 3, 79 % 5) == (2, 2, 4, 2, 4)
    assert 11**4 < low and 79**2 < low
    known = {*prefix, q, 11, 79}
    assert all(phase_at(p) in (None, 0, 1) for p in known - {q})
    large = fermat['verify_phase_two_factor'](factor)
    assert (17 % 3, 17 % 5, large % 3, large % 5) == (2, 2, 2, 3)
    assert 17**4 < low
    phase_two = {17, large}

    phase_four = (4365089, 58689313)
    # Each candidate 11 exponent uses two optional recipients. At phase
    # three or six four other recipients are forced. Phase four has three.
    for phase, roots in ((3, (257, 311537, 70569649)), (4, phase_four), (6, (641, 2689, 21377))):
        assert len(set(roots)) == len(roots) and not set(roots) & known
        assert all(factor(r) == {r: 1} for r in roots)
        quotient, remainder = divmod(q**(1 << phase) + 1, 2 * prod(roots))
        assert not remainder and quotient > 1 and gcd(quotient, 2 * prod(roots) * prod(known)) == 1
    phase_four_extra = (q**16 + 1) // (2 * prod(phase_four))
    huge = q**10
    assert (q**32 + 1) // 2 > huge**3

    for exponent, other, saturated, left_boxes, right_boxes in (
        (6, (61, 1117), 3 * 5 * 7 * 13, power_boxes(61, 12, low, 3 * 5 * 7 * 13),
         power_boxes(1117, 7, low, 3 * 5 * 7 * 13)),
        (8, (17, 6304673), 3 * 5 * 7, power_boxes(17, 16, low, 3 * 5 * 7),
         [(Fraction(1), abundance(6304673**4))]),
        (10, (61, 212601841), 3 * 5 * 7, power_boxes(61, 12, low, 3 * 5 * 7),
         power_boxes(212601841, 3, low, 3 * 5 * 7)),
    ):
        assert not set(other) & known and all(factor(p) == {p: 1} for p in other)
        assert (11**exponent + 1) % prod(other) == 0
        assert all(phase_at(p) is None or p == 17 for p in other)
        if exponent == 6:
            assert (11**exponent + 1) % 13 == 0
        elif exponent == 8:
            assert (6304673 % 3, 6304673 % 5) == (2, 3)

        # Each smaller even exponent at 79 would need six optional bases,
        # allowing for the sharing of 17 in phase two.
        for e79, roots in ((4, (41, 433, 1097)), (6, (3121, 3169, 12289)),
                           (8, (17, 97, 6481, 70978049))):
            assert not set(roots) & known and (79**e79 + 1) % prod(roots) == 0
            assert all(factor(r) == {r: 1} and (phase_at(r) is None or r == 17) for r in roots)
            recipients = set(other) | set(roots)
            assert len(recipients) >= 5 and len(recipients | phase_two) > 5

        # At phase four the quotient can occupy only one remaining slot.
        # At any higher phase it is enough to bound the largest of the
        # at most three q recipients below by q^10.
        fixed_upper = [abundance(11**exponent), *(max(upper for _, upper in boxes)
                       for boxes in (left_boxes, right_boxes)), abundance(79**10)]
        assert prod((*fixed_upper, abundance(q**16), abundance(phase_four_extra),
                     *map(abundance, phase_four))) < target
        for phase in (2, 5):
            values = []
            one_free = phase == 2 and exponent != 8
            extra_17 = power_boxes(17, 16, low, saturated) if one_free else [(1, 1)]
            for left, right, power_17 in product(left_boxes, right_boxes, extra_17):
                lowers, uppers = zip(left, right, power_17)
                upper_target = target / (abundance(11**exponent) * prod(lowers))
                transfer_upper = (abundance(q**4) * abundance(large**4) if phase == 2
                                  else abundance(q**32) * abundance(huge))
                lower_target = target / (abundance(11**exponent) * abundance(79**10)
                                         * transfer_upper * prod(uppers))
                assert upper_target > lower_target > 1
                scan = one_values if one_free else first_values
                values.extend(scan(lower_target, upper_target, low, saturated))
            if exponent == 6 or one_free:
                assert not values
            else:
                if exponent == 8:
                    assert values == [138661, 138661]
                else:
                    assert sorted(values) == [138661] * 6 + [140065]
                    assert factor(140065) == {5: 1, 109: 1, 257: 1}
                # With 17, 6304673 and this first value, three other
                # recipients would exceed the total of five optional bases.
                assert factor(138661) == {138661: 1}
                assert factor(138661 + 1) == {2: 1, 19: 1, 41: 1, 89: 1}
                assert not {19, 41, 89} & (known | set(other) | {138661})
    print(f'{prefix}: the exponent at 11 is at least twelve in the eight-future case.')


if __name__ == '__main__':
    verify()
