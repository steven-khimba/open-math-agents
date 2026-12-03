"""Positive-core allocation tests at binary charges 17 and 18."""

from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_odd import refined_chain_bound


BITS = 14
TINY = Fraction(1, 2**760)


def normalized_gain(j):
    power = 5**j
    return Fraction(power, 1 << (power.bit_length() - 1))


_, leaves = eligible_subtrees(5, 1 << BITS)
fresh = 1 / (1 - omitted_leaf_tail(BITS, True, 5))
caps = {p: refined_chain_bound(p, 3) for p in leaves}


def cap(forbidden):
    return fresh * prod(value for p, value in caps.items() if p not in forbidden)


fixed = Fraction(320, 313)
for w, marked, excluded in [(17, {7, 19, 31}, set()), (18, {19, 31}, {7})]:
    core_gain = 2 / (normalized_gain(w) * (1 + Fraction(1, 5**556)))
    for p in excluded:
        assert core_gain < fixed * Fraction(p + 1, p)
    for p in marked:
        assert fixed * cap({79, p} | excluded) < core_gain
    # Covers both odd a >= 613 and t >= 13 after removing ordinary 3
    # and, in the latter case, the large terminal supplying 3.
    correction = (1 + Fraction(1, 2**613)) * (1 + Fraction(1, 32769))
    assert cap(marked | {79}) < Fraction(3, 4) * normalized_gain(w) / correction
    print(w, 'positive core needs', sorted(marked), 'excluded at odd and high binary heights')

pairs = [
    (i, j) for i in range(1, 17) for j in range(i, 18 - i)
    if normalized_gain(i) * normalized_gain(j) <= normalized_gain(17) * (1 + TINY)**2
]
assert pairs == [(1, 16), (4, 13), (7, 10)]
for i, j in pairs:
    assert max(normalized_gain(i), normalized_gain(j)) / (1 - TINY) < Fraction(4, 3)
    assert normalized_gain(i) / (1 + TINY) > cap({7, 79})
    assert normalized_gain(j) / (1 + TINY) > cap({7, 19, 79})
print('17 height one: the first pair uses 7 and 19 in separate packets')
