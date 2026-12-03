"""Identify the small first parents of 11 at adjusted charge 11."""

from collections import defaultdict
from fractions import Fraction
from functools import cache

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_height_one_charge18 import normalized_gain
from check_q5_e556_low_binary_charge import subtrees


BITS = 15
CUTOFF = 1 << BITS
DELTA = Fraction(1, 2**760)


def check(divided):
    target = normalized_gain(11)
    lower = target / (1 + DELTA)
    upper = target / (1 - DELTA)
    _, positive_leaves = eligible_subtrees(5, CUTOFF)
    leaf_bits = {p: 1 << i for i, p in enumerate(positive_leaves)}
    need_three = 1 << len(positive_leaves)
    forbidden = {7, 19, 31, 79}
    blocked = sum(leaf_bits[p] for p in forbidden)
    fresh = omitted_leaf_tail(BITS, True, 5)
    options = defaultdict(list)

    for p, tree in subtrees(CUTOFF).items():
        labels = tree.labels
        if p == 3 or labels & forbidden:
            continue
        if any(q % 3 != 1 and q not in (3, 11) for q in labels):
            continue
        gain = Fraction((1 << tree.span) * 5**tree.charge, p)
        if tree.charge > 11 - divided or gain > upper:
            continue
        mask = sum(leaf_bits[q] for q in labels if q in leaf_bits)
        if 3 in labels:
            mask |= need_three
        parent = next((q for q in labels if (q + 1) % 11 == 0), 0)
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            options[bit].append((mask, tree.charge, gain, parent))
            remaining ^= bit

    @cache
    def greatest(mask, charge):
        if not mask:
            return Fraction(1)
        bit = mask & -mask
        best = Fraction(0) if bit & need_three else greatest(mask ^ bit, charge)
        for used, cost, increase, _ in options[bit]:
            if used & mask == used and cost <= charge:
                best = max(best, increase * greatest(mask ^ used, charge - cost))
        return best

    nodes = 0
    parents = set()

    def visit(mask, charge, gain, selected, parent):
        nonlocal nodes
        nodes += 1
        if gain > upper:
            return
        remainder = fresh + Fraction(2 * (selected + bin(mask).count('1')), CUTOFF)
        if gain * greatest(mask, charge) < lower * (1 - remainder):
            return
        if not mask:
            parents.add(parent)
            return
        bit = mask & -mask
        for used, cost, increase, new_parent in options[bit]:
            if used & mask == used and cost <= charge:
                assert not (parent and new_parent)
                visit(mask ^ used, charge - cost, gain * increase, selected + 1, parent or new_parent)
        if not bit & need_three:
            visit(mask ^ bit, charge, gain, selected, parent)

    initial = ((1 << (len(positive_leaves) + 1)) - 1) ^ blocked
    visit(initial, 11 - divided, Fraction(1), 0, 0)
    assert parents == {0, 2749, 7039, 17599}
    assert nodes == (330199 if divided else 495907)
    assert 2749 - 1 == 4 * 3 * 229
    assert 7039 % 4 == 17599 % 4 == 3
    print('adjusted charge 11, local charge', 11 - divided, 'cut states', nodes)
    print('first parent may be above the cut, or in', sorted(parents - {0}))


if __name__ == '__main__':
    for divided in (False, True):
        check(divided)
