"""Check that private forests for the specified 3-power cores retain charge."""

from fractions import Fraction


def gain(num, den):
    return Fraction(num, den)


HIGH_LEAF_CAP = gain(12285, 12281)
NO_SEVEN_CAP = gain(313098240, 294903653)
NEUTRAL_INTERVALS = (
    (gain(1, 1), HIGH_LEAF_CAP),
    (gain(128, 127), gain(128, 127) * gain(65024, 65022) * HIGH_LEAF_CAP),
    (gain(32, 31), gain(32, 31) * gain(992, 990) * HIGH_LEAF_CAP),
    (gain(4096, 3937), gain(4096, 3937) * gain(992, 990) * gain(7874, 7872) * HIGH_LEAF_CAP),
    (gain(64, 61), gain(64, 61) * gain(488, 486) * HIGH_LEAF_CAP),
    (gain(8192, 7747), gain(8192, 7747) * gain(1952, 1950) * gain(7874, 7872) * HIGH_LEAF_CAP),
    (gain(65536, 61849), NO_SEVEN_CAP),
)


def check_separation(lower, upper, charge):
    correction = gain(1, 1 << 30)
    assert 1 + correction < lower <= upper < 2
    assert all(upper < lo or hi < lower for lo, hi in NEUTRAL_INTERVALS)
    neutral_ceiling = max(hi for _, hi in NEUTRAL_INTERVALS if hi < lower)
    vertex_bound = 50_000 if charge <= 14 else 170_000
    assert correction + gain(6 * charge, 2 * vertex_bound - 1) < lower - neutral_ceiling


def check_two_low_charges():
    one_path_without_five = max(gain(12, 11) * gain(176, 174),
                                gain(12, 11) * gain(44, 43) * gain(1376, 1374),
                                gain(24, 23) * gain(92, 90))
    one_charge_caps = {
        8: NO_SEVEN_CAP * gain(4, 3),
        9: NO_SEVEN_CAP * one_path_without_five,
        14: HIGH_LEAF_CAP * gain(112, 111) * gain(18, 17) * gain(68, 66),
    }
    for charge, cap in one_charge_caps.items():
        numerator = 3**charge
        lane = gain(numerator, 1 << (numerator.bit_length() - 1))
        assert cap + gain(6 * charge, 3999) + gain(1, 1 << 30) < lane


def charged_path_cap(p):
    return gain(p + 1, p) * gain(4 * p, 4 * p - 2)


def check_three_low_charges():
    path_eleven = max(gain(12, 11) * gain(110, 108),
                      gain(12, 11) * gain(44, 43) * gain(860, 858))
    two_charges_e11 = NO_SEVEN_CAP * max(
        charged_path_cap(11) * charged_path_cap(17),
        charged_path_cap(5) * charged_path_cap(17),
        charged_path_cap(5) * path_eleven,
    )
    path_seventeen = max(gain(18, 17) * gain(272, 270),
                          gain(18, 17) * gain(68, 67) * gain(2144, 2142))
    path_twenty_nine = gain(30, 29) * gain(464, 462)
    two_charges_e19 = gain(112, 111) * HIGH_LEAF_CAP * max(
        charged_path_cap(29) * charged_path_cap(41),
        path_seventeen * max(path_twenty_nine, charged_path_cap(41)),
    )
    for charge, bound, cap in ((8, 2000, two_charges_e11), (14, 3500, two_charges_e19)):
        numerator = 3**charge
        lane = gain(numerator, 1 << (numerator.bit_length() - 1))
        assert cap + gain(6 * charge, 2 * bound - 1) + gain(1, 1 << 30) < lane


def check():
    for label, divisor in ((121, 11), (247, 13), (253, 11), (1015, 5),
                           (4063, 17), (16255, 5), (2047, 23), (85, 5), (343, 7),
                           (115, 5), (133, 7), (535, 5)):
        assert 1 < divisor < label and label % divisor == 0
    assert NO_SEVEN_CAP == gain(2048, 1947) * gain(112, 111) * HIGH_LEAF_CAP
    assert all(lo <= hi for lo, hi in NEUTRAL_INTERVALS)

    for charge in range(1, 34):
        numerator = 3**charge
        lane = gain(numerator, 1 << (numerator.bit_length() - 1))
        for exponent in range(1, 12):
            target = lane * (1 + gain(1, 1 << exponent))
            if target >= 2:
                target /= 2
            check_separation(target, target, charge)

        # Also includes the case with shared binary seed 1.
        upper = lane * (1 + gain(1, 1 << 12))
        check_separation(lane, upper, charge)

    check_two_low_charges()
    check_three_low_charges()
    print("No neutral gain for private charge 1 through 33, at any shared exponent.")
    print("A charged vertex lies below 170000, or below 50000 if private charge is at most 14.")
    print("For the three stated cores and shared seed 1 or 3, at least two lie below 2000.")
    print("For 3^11 at least three lie below 2000; for 3^19 at least three lie below 3500.")


if __name__ == "__main__":
    check()
