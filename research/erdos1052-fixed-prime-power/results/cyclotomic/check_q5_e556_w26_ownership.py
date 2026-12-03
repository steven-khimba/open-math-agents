"""Verify the binary and core ownership restrictions at charge 26."""

from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_height_one_charge18 import check_regular_packet, normalized_gain
from check_q5_odd import chain_bound, refined_chain_bound, successor


DELTA = Fraction(1, 2**760)
CHARGE = 26
FIXED = Fraction(320, 313)


def upper_cap(forbidden):
    _, leaves = eligible_subtrees(5, 1 << 14)
    return prod(refined_chain_bound(p, 3) for p in leaves if p not in forbidden) / (
        1 - omitted_leaf_tail(14, True, 5)
    )



def check_ownership():
    whole = normalized_gain(CHARGE)
    core_gain = 2 / (whole * (1 + Fraction(1, 5**556)))
    assert whole < Fraction(4, 3)
    assert FIXED * upper_cap({79}) < core_gain
    pairs = [
        (i, j) for i in range(1, CHARGE) for j in range(i, CHARGE - i + 1)
        if normalized_gain(i) * normalized_gain(j) <= whole * (1 + DELTA)**2
    ]
    assert pairs == [(1, 25), (4, 22), (7, 19), (10, 16), (13, 13)]
    assert all(i + j == CHARGE and normalized_gain(i) * normalized_gain(j) == whole for i, j in pairs)

    assert normalized_gain(1) / (1 + DELTA) > upper_cap({7, 79})
    check_regular_packet(1, True, {79})
    for unavailable in ({19, 79}, {31, 79}):
        check_regular_packet(1, False, unavailable)
    without_small_leaves = upper_cap({7, 19, 31, 79})
    assert normalized_gain(25) / (1 + DELTA) > without_small_leaves

    assert normalized_gain(4) / (1 + DELTA) > upper_cap({7, 79})
    assert normalized_gain(22) / (1 + DELTA) > without_small_leaves
    for divided in (False, True):
        check_regular_packet(4, divided, {19, 31, 79})

    assert normalized_gain(7) / (1 + DELTA) > upper_cap({7, 79})
    for ordinary in (19, 10, 16, 13):
        assert normalized_gain(ordinary) / (1 + DELTA) > upper_cap({7, 19, 79})

    without_seven_nineteen = upper_cap({7, 19, 79})
    assert FIXED * Fraction(4, 3) * Fraction(30, 29) * (
        1 + Fraction(2, 4 * 29 - 2)
    ) * without_seven_nineteen < core_gain
    assert successor(23, 4) == (229, 10)
    assert FIXED * Fraction(4, 3) * Fraction(24, 23) * chain_bound(
        229
    ) * without_seven_nineteen < core_gain
    assert (17 + 1) % 9 == 0

    paid = FIXED * Fraction(4, 3) * Fraction(12, 11)
    assert paid * Fraction(32, 31) * Fraction(44, 43) > core_gain
    assert paid * Fraction(32, 31) * Fraction(110, 109) > core_gain
    assert successor(11, 10) == (109, 10)
    assert successor(11, 16) == (241, 22)
    assert paid * without_small_leaves * max(
        refined_chain_bound(109, 3), chain_bound(241)
    ) < core_gain
    print('26: a=2*ell, binary 7/19, core supplier 11; either core 31 without 43/109 or core 43 without 31')

    # If the core owns 31, the first two pairs with (4,22) or (7,19)
    # force 19 in their second packet and strand their 7-owning packet.
    for divided in (False, True):
        check_regular_packet(7, divided, {19, 31, 79})


def check_orientation():
    assert normalized_gain(13) / (1 + DELTA) > upper_cap({7, 31, 79})
    assert normalized_gain(10) / (1 + DELTA) > upper_cap({7, 31, 79})

    assert normalized_gain(13) / (1 + DELTA) > upper_cap({7, 31, 79})
    assert normalized_gain(10) / (1 + DELTA) > upper_cap({7, 31, 79})
    for adjusted in (13, 16):
        for divided in (False, True):
            check_regular_packet(adjusted, divided, {19, 31, 79})
    print('No (13,13) pair; in (10,16), 7 belongs to the charge-10 packet')


def compatible_core31_masks():
    _, positive_leaves = eligible_subtrees(5, 1 << 14)
    targets = sum(1 << positive_leaves.index(p) for p in (127, 199))
    union_counts = []
    unions = set()
    for divided in (False, True):
        low = check_regular_packet(16, divided, {7, 31, 79}, {19}, collect_masks=True)
        high = check_regular_packet(10, not divided, {19, 31, 79}, {7}, collect_masks=True)
        disjoint_unions = {i | j for i in low for j in high if not i & j}
        assert all(mask & targets == targets for mask in disjoint_unions)
        unions.update(disjoint_unions)
        union_counts.append(len(disjoint_unions))
    assert union_counts == [138, 130]
    print('core 31: adjusted pair (10,16), binary 127/199, compatible unions', union_counts)
    minimal = {
        x for x in unions
        if not any(x != y and x & y == y for y in unions)
    }
    assert len(minimal) == 6
    return positive_leaves, minimal


if __name__ == '__main__':
    check_ownership()
    check_orientation()
    compatible_core31_masks()
