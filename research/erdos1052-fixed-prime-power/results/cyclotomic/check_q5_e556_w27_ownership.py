"""Verify the binary and core ownership restrictions at charge 27."""

from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_height_one_charge18 import normalized_gain
from check_q5_odd import chain_bound, refined_chain_bound, successor


DELTA = Fraction(1, 2**760)
CHARGE = 27
FIXED = Fraction(320, 313)


def upper_cap(forbidden):
    _, leaves = eligible_subtrees(5, 1 << 14)
    return prod(refined_chain_bound(p, 3) for p in leaves if p not in forbidden) / (
        1 - omitted_leaf_tail(14, True, 5)
    )


whole = normalized_gain(CHARGE)
core_correction = 1 + Fraction(1, 5**556)
binary_correction = 1 + Fraction(1, 2**613)
core_gain = 2 / (whole * core_correction)
binary_min = whole / binary_correction
assert core_gain < Fraction(4, 3)
assert FIXED * upper_cap({79}) * binary_correction * core_correction < 2
assert FIXED * upper_cap({7, 79}) < core_gain
assert FIXED * Fraction(8, 7) * Fraction(14, 13) > core_gain
assert successor(7, 2) == (13, 2)
assert successor(7, 8) == (97, 14)
assert (97 + 1) % 7**2 == 0
assert successor(7, 20) == (139, 20)
assert FIXED * Fraction(8, 7) * chain_bound(139) * upper_cap({7, 19, 31, 79}) < core_gain


def supplier_cap(s, forbidden):
    return Fraction(4, 3) * Fraction(s + 1, s) * (
        1 + Fraction(2, 4 * s - 2)
    ) * upper_cap(forbidden)


assert successor(11, 4) == (43, 4)
assert successor(11, 10) == (109, 10)
above_eleven = max(refined_chain_bound(43, 3), chain_bound(109))
paid = Fraction(4, 3) * Fraction(12, 11)
assert supplier_cap(17, {7, 19, 79}) < binary_min
assert paid * above_eleven * upper_cap({7, 19, 79}) < binary_min

assert supplier_cap(23, {7, 31, 79}) < binary_min
assert (17 + 1) % 9 == 0

pairs = [
    (i, j) for i in range(1, CHARGE) for j in range(i, CHARGE - i + 1)
    if normalized_gain(i) * normalized_gain(j) <= whole * (1 + DELTA)**2
]
assert all(
    normalized_gain(i) * normalized_gain(j) * Fraction(4, 3) > whole * (1 + DELTA)**2
    for i, j in pairs
)
special = [
    (i, j) for a, b in pairs for i, j in ((a, b), (b, a))
    if normalized_gain(j) / (1 - DELTA) >= Fraction(4, 3)
    and normalized_gain(i) / (1 + DELTA) <= upper_cap({7, 31, 79})
]
assert special == [(25, 2), (22, 5), (19, 8), (16, 11)]
assert all(i + j == CHARGE and normalized_gain(i) * normalized_gain(j) == whole for i, j in special)
assert all(normalized_gain(i) / (1 + DELTA) > upper_cap({7, 19, 31, 79}) for i, _ in special)
assert paid * above_eleven * upper_cap({7, 19, 31, 79}) < normalized_gain(2) / (1 + DELTA)
print('27: a=2*ell, core 7/31 and no19; binary supplier 11, regular leaf 19')
print('regular and special adjusted pairs', special[1:])
