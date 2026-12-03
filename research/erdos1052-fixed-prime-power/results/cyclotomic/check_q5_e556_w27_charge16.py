"""Verify the high-resolution regular packet restrictions at adjusted charge 16."""

from fractions import Fraction
from math import prod

from check_q5_e556_height_one_charge18 import check_regular_packet
from check_q5_e556_w27_conditional_ownership import (
    DELTA,
    factor,
    normalized,
    packet_cap,
    path_catalog,
)


def main():
    base = path_catalog()
    target = normalized(16)
    lower = target / (1 + DELTA)
    upper = target / (1 - DELTA)
    forbidden = {7, 31, 79, 157, 313}
    assert packet_cap(
        base, {37}, forbidden | {73}, Fraction(1), upper, paid_descendants={19},
    ) < lower
    assert (73 + 1, 37 + 1, 19 + 1) == (2*37, 2*19, 4*5)

    assert packet_cap(
        base, {73}, forbidden | {127, 499}, Fraction(1), upper,
        paid_descendants={19, 37},
    ) < lower
    for divided in (False, True):
        # If both 199 and 499 are absent, the earlier ownership
        # test requires 127 in addition to the 19-37-73 chain.
        check_regular_packet(
            16, divided, {7, 31, 79, 199, 499}, {19, 127}, bits=16,
            required_ancestry=(19, 73),
        )

    assert prod(factor(p) for p in (19, 37, 73, 127, 199, 7245)) > upper
    print('73 is regular; regular owns at least two of 127/199/499')
    print('with regular 127/199, no further ordinary regular label is at most 7245')


if __name__ == '__main__':
    main()
