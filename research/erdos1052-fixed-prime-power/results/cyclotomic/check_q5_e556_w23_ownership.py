"""Verify the binary and core ownership restrictions at charge 23."""

from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_height_one_charge18 import check_regular_packet, normalized_gain
from check_q5_odd import refined_chain_bound


DELTA = Fraction(1, 2**760)
CHARGE = 23
FIXED = Fraction(320, 313)


def upper_cap(forbidden):
    _, leaves = eligible_subtrees(5, 1 << 14)
    return prod(refined_chain_bound(p, 3) for p in leaves if p not in forbidden) / (
        1 - omitted_leaf_tail(14, True, 5)
    )


whole = normalized_gain(CHARGE)
core_gain = 2 / (whole * (1 + Fraction(1, 5**556)))
assert FIXED * upper_cap({79}) < core_gain
pairs = [
    (i, j) for i in range(1, CHARGE) for j in range(i, CHARGE - i + 1)
    if normalized_gain(i) * normalized_gain(j) <= whole * (1 + DELTA)**2
]
assert pairs == [(1, 22), (4, 19), (7, 16), (10, 13)]
assert all(i + j == CHARGE for i, j in pairs)
assert all(normalized_gain(i) * normalized_gain(j) == whole for i, j in pairs)

assert normalized_gain(1) / (1 + DELTA) > upper_cap({7, 79})
check_regular_packet(1, True, {79})
for unavailable in ({19, 79}, {31, 79}):
    check_regular_packet(1, False, unavailable)
assert normalized_gain(22) / (1 + DELTA) > upper_cap({7, 19, 31, 79})

for i, j in pairs[1:]:
    assert normalized_gain(j) / (1 + DELTA) > upper_cap({7, 19, 79})
    if i != 10:
        assert normalized_gain(i) / (1 + DELTA) > upper_cap({7, 79})
        for divided in (False, True):
            check_regular_packet(i, divided, {19, 31, 79})
    else:
        assert normalized_gain(i) / (1 + DELTA) > upper_cap({7, 19, 79})
        assert min(normalized_gain(i), normalized_gain(j)) / (1 + DELTA) > upper_cap({7, 31, 79})

supplier = 23
assert FIXED * Fraction(4, 3) * Fraction(supplier + 1, supplier) * (
    1 + Fraction(2, 4 * supplier - 2)
) * upper_cap({7, 19, 31, 79}) < core_gain
assert (17 + 1) % 9 == 0
assert FIXED * Fraction(4, 3) * Fraction(12, 11) * Fraction(44, 43) > core_gain
print('23: a=2*ell, binary leaves 7/19/31, core supplier 11, core 43 forbidden')
