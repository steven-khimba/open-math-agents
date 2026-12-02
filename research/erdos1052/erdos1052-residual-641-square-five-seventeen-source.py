"""Verify source cuts for (5, 17) after removing singleton 641 squared."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
CENTER = 205_441
FIRST_RETURN = 2_053_769**2
FIXED = {5: 1, 17: 1, 641: 2}
TARGET = Fraction(5_570_560, 5_546_907)
WIDTH = 16


def verify_first_return():
    assert FACTOR(CENTER) == {CENTER: 1}
    period = CENTER - 1
    generator = 13
    assert pow(generator, period, CENTER) == 1
    assert all(pow(generator, period // p, CENTER) != 1 for p in FACTOR(period))
    for exponent in range(2, FIRST_RETURN.bit_length()):
        common = gcd(exponent, period)
        if (period // 2) % common:
            continue
        stride = period // common
        log = ((period // 2 // common) * pow(exponent // common, -1, stride)) % stride
        residue = pow(generator, log, CENTER)
        multiplier = pow(generator, stride, CENTER)
        for _ in range(common):
            prime = residue
            while prime**exponent < FIRST_RETURN:
                if prime not in FIXED and prime**exponent % 4 == 1:
                    assert FACTOR(prime) != {prime: 1}, (prime, exponent)
                prime += CENTER
            residue = residue * multiplier % CENTER
    assert FACTOR(2_053_769) == {2_053_769: 1}
    assert FIRST_RETURN % 4 == 1 and (FIRST_RETURN + 1) % (2 * CENTER) == 0


def verify_return_floors():
    generator = 13
    assert pow(generator, CENTER - 1, CENTER**2) != 1
    for copies, floor in ((2, 10**21), (3, 10**31)):
        modulus = CENTER**copies
        period = (CENTER - 1) * CENTER**(copies - 1)
        for exponent in range(2, floor.bit_length()):
            common = gcd(exponent, period)
            if (period // 2) % common:
                continue
            stride = period // common
            log = ((period // 2 // common) * pow(exponent // common, -1, stride)) % stride
            residue = pow(generator, log, modulus)
            multiplier = pow(generator, stride, modulus)
            for _ in range(common):
                # The least odd representative at least three, with the
                # additional requirement x=1 mod 4 for odd exponents.
                base = residue if residue >= 3 else residue + modulus
                if base % 2 == 0:
                    base += modulus
                if exponent % 2 and base % 4 == 3:
                    base += 2 * modulus
                assert base**exponent % 4 == 1 and base**exponent >= floor
                residue = residue * multiplier % modulus


def verify_large_recipients():
    fourth = (CENTER**4 + 1) // 2
    eighth = (CENTER**8 + 1) // 2
    proven = {3, 739, 73_020_769}
    for prime in proven:
        assert FACTOR(prime) == {prime: 1}
    for prime, factors in ((fourth, (739, 73_020_769)), (eighth, (3, fourth))):
        divisor = prod(factors)
        assert set(factors) <= proven and divisor > isqrt(prime)
        assert (prime - 1) % divisor == 0 and pow(2, prime - 1, prime) == 1
        assert all(gcd(pow(2, (prime - 1) // p, prime) - 1, prime) == 1 for p in factors)
        proven.add(prime)
    assert FACTOR(3_556_801) == {3_556_801: 1}
    assert ((CENTER**16 + 1) // 2) % 3_556_801 == 0


def least_exponent(prime, exponent):
    return exponent + int(prime % 4 == 3 and exponent % 2)


def replay_sources(inputs, outside, floors, widths):
    input_product = prod(prime**exponent for prime, exponent in inputs.items())
    caps = {5: 1, 17: 1, 641: 0} | dict.fromkeys(inputs, 0)
    stats = {}
    for width in widths:
        visits = bound = 0
        outputs = tuple(SOURCE['output_windows'](input_product, width, TARGET, caps))
        for output in outputs:
            result = SOURCE['exclude_rows'](
                width, inputs, FACTOR(output), outside, floors, (CENTER, FIRST_RETURN),
                successor_coprime=1, least_exponent=least_exponent,
            )
            visits += result[0]
            bound = max(bound, result[1])
        if outputs:
            stats[width] = (len(outputs), visits, bound)
    return stats


def verify_three_row_source():
    input_product = 27 * CENTER
    first_output = next(SOURCE['output_windows'](input_product, 3, TARGET,
                                                 {3: 0, 5: 1, 17: 1, 641: 0, CENTER: 0}))
    assert first_output == 693_365
    minimum = Fraction(8 * first_output, input_product)

    # If 3 returns to the centre, it has exponent at least 20. The third
    # row supplies at least the missing 17 copies of 3; the centre supplies none.
    assert all(pow(3, e, CENTER) != CENTER - 1 for e in range(6, 20, 2))
    assert CENTER % 3 == 1
    assert ABUNDANCE(3**20) * ABUNDANCE(CENTER**2) * ABUNDANCE(2 * 3**17 - 1) < minimum

    # Otherwise the third row returns to the centre and has the large floor.
    cap = ABUNDANCE(CENTER**2) * ABUNDANCE(FIRST_RETURN)
    assert ABUNDANCE(3**12) * cap < minimum
    for exponent in (6, 8, 10):
        lower = Fraction(input_product, 8) * ABUNDANCE(3**exponent)
        assert lower // 1 == (lower * cap) // 1


def replay_complements():
    stats = {}
    outside = set(FIXED) | {3, CENTER}
    caps = {3: 0, 5: 1, 17: 1, 641: 0, CENTER: 0}
    for width in range(10, WIDTH):
        visits = bound = 0
        outputs = tuple(SOURCE['output_windows'](27 * CENTER, width, TARGET, caps))
        for output in outputs:
            supplies = FACTOR(output)
            incoming = Counter({p: e for p, e in supplies.items() if p not in (5, 17)})
            outgoing = Counter({p: 1 for p in (5, 17) if p not in supplies})
            result = SOURCE['exclude_rows'](
                WIDTH - width, incoming, outgoing, outside, {},
                successor_coprime=1, least_exponent=least_exponent,
            )
            visits += result[0]
            bound = max(bound, result[1])
        if outputs:
            stats[width] = (len(outputs), visits, bound)
    return stats


def verify_odd_center_exponent():
    supplied = FACTOR((CENTER + 1) // 2)
    assert supplied == {139: 1, 739: 1}
    result = SOURCE['ORDERED']['branch'](
        FIXED, {3: 6}, FACTOR, THIRTEEN['first_exponent'],
        relaxed_row=(CENTER, 3), known_successor=supplied,
        relaxed_return_floors=(3, FIRST_RETURN, 10**21),
    )
    assert result == (254_004, 4_566_843_324_671_224), result
    print('Odd exponents on 205441 are excluded in 254,004 states.', flush=True)


def verify_large_odd_divisor_floor():
    recipient_base_floor = 8 * 11 + 1
    recipient_value_floor = 10**16
    baseline_value_floor = 3_556_801**2
    assert recipient_base_floor > max(3, 5, 17)
    assert 641**2 < recipient_value_floor
    assert pow(CENTER, 32, 641) == 640
    assert 2 * 11 * (recipient_value_floor - 1)**13 < CENTER**40
    assert 2 * (baseline_value_floor - 1)**13 < CENTER**64 + 1
    assert (CENTER**4 + 1) // 2 > 3_556_801
    assert (CENTER**8 + 1) // 2 > 3_556_801


def verify_direct_odd_layer_supply():
    assert all(pow(CENTER, 4, p) == 1 for p in (3, 5, 17))
    assert 641 - 1 == 10 * 64 and pow(CENTER, 32, 641) == 640
    recipient_slots = WIDTH - 4
    for divisor, floor in ((3, 10**3), (5, 10**7), (7, 3 * 10**10), (11, 3 * 10**17)):
        assert 2 * divisor * (floor - 1)**recipient_slots < CENTER**(4 * (divisor - 1))
    assert 3609 < 4 * 11 * (8 * 11 + 1)
    for prime, power, digits in ((3, 2, 11), (5, 2, 38), (7, 2, 81), (11, 2, 212)):
        minimum_power = 4 * (prime**power - prime**(power - 1))
        assert 2 * prime * (10**digits - 1)**(recipient_slots - power + 1) < CENTER**minimum_power


def verify_analytic_odd_divisor_cap():
    numerator = TARGET.numerator
    c = 14 * (2 * numerator + 1)
    assert 4 * numerator < 2**25 and c < 2**28
    assert 25 + 28 * (2**14 - 1) < 458_750
    assert CENTER**5 > 2**88 and 2 * 85_000 < 2**18
    assert 88 * (4 * (85_000 - 1) // 5) - 18 > 13 * 458_750


def verify_baseline_return_bounds():
    fourth = (CENTER**4 + 1) // 2
    eighth = (CENTER**8 + 1) // 2
    sixteenth = 3_556_801
    for prime, order, factors in (
            (fourth, 1070, (2, 5, 107)),
            (eighth, 1070, (2, 5, 107)),
            (sixteenth, 20544, (2, 3, 107))):
        assert FACTOR(order).keys() == set(factors)
        assert pow(prime, order, CENTER) == 1
        assert all(pow(prime, order // p, CENTER) != 1 for p in factors)
    residue = (pow(fourth, 535, CENTER**2) + 1) % CENTER**2
    assert 0 < residue < CENTER**2 and residue % CENTER == 0
    assert 3609 < CENTER and eighth**535 > CENTER**3610 and 20544 // 2 > 3609
    assert tuple((1 << phase) * 11 - maximum_return for phase, maximum_return
                 in ((2, 1), (3, 0), (4, 0))) == (43, 88, 176)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    target = SOURCE['ORDERED']['TARGET'] / prod(ABUNDANCE(p**e) for p, e in FIXED.items())
    assert target == TARGET
    assert SOURCE['ORDERED']['TWO_SIMPLE']['incoming_for'](FIXED, FACTOR) == {
        3: 3, 641: 2, CENTER: 1,
    }
    caps = {5: 1, 17: 1, 641: 0}
    for input_product in (1, 27):
        assert all(not tuple(SOURCE['output_windows'](input_product, width, TARGET, caps))
                   for width in range(1, WIDTH + 1))
    verify_first_return()
    verify_return_floors()
    verify_large_recipients()
    assert ((CENTER**2 + 1) // 2) % 17**2 == 0
    assert pow(CENTER, 32, 641) == 640
    assert 5 * 17 * pow(27 * CENTER, -1, 4) % 4 == 3
    assert FACTOR(21) != {21: 1} and 13**5 > 29**3
    bound = ABUNDANCE(CENTER**2) * ABUNDANCE(FIRST_RETURN)
    assert not tuple(SOURCE['output_windows'](CENTER, 2, bound, caps | {CENTER: 0}))
    center_only = replay_sources(Counter({CENTER: 1}), set(FIXED) | {3},
                                 {CENTER: 2}, range(3, WIDTH + 1))
    assert center_only == {
        3: (52, 120, 60_364),
        4: (26, 108, 572_785),
        5: (13, 114, 413_769),
        6: (7, 152, 9_708_991),
        7: (3, 144, 198_244_723),
        8: (2, 605, 77_699_475),
        10: (1, 677, 122_095_778),
    }, center_only
    print('No source contains 205441 without 3: 104 targets rejected in 1,920 states.', flush=True)
    verify_three_row_source()
    both = replay_sources(Counter({3: 3, CENTER: 1}), set(FIXED),
                          {3: 6, CENTER: 2}, range(4, 10))
    assert both == {
        4: (471, 1599, 6_430_458),
        5: (235, 1415, 76_037_371),
        6: (116, 1954, 123_394_320),
        7: (60, 2370, 1_915_823_421),
        8: (29, 2465, 207_766_172),
        9: (16, 9803, 13_022_071_326),
    }, both
    print('Sources containing both seeded rows and of widths 4–9 fail in 19,606 states.', flush=True)
    complements = replay_complements()
    assert complements == {
        10: (7, 243, 2_140_062),
        11: (4, 77, 291_220),
        12: (2, 7, 31_072),
        13: (1, 1, 1464),
    }, complements
    print('All remaining proper sources fail their complement checks. The 16 rows form one component.',
          flush=True)
    verify_odd_center_exponent()
    verify_large_odd_divisor_floor()
    verify_direct_odd_layer_supply()
    verify_analytic_odd_divisor_cap()
    verify_baseline_return_bounds()


if __name__ == '__main__':
    verify()
