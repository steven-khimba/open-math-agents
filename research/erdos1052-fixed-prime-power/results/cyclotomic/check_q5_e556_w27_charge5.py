"""Exclude adjusted charge five for the packet containing 3 at w=27."""

from collections import defaultdict
from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_height_one_charge18 import normalized_gain
from check_q5_e556_low_binary_charge import subtrees
from check_q5_odd import chain_bound, refined_chain_bound, successor


DELTA = Fraction(1, 2**760)
FORBIDDEN = {7, 19, 31, 79, 157, 313}
FORCED = {3, 11, 43}
BITS = 18
CUTOFF = 1 << BITS


def gain(p):
    return Fraction(p + 1, p)


def main():
    target = normalized_gain(5)
    lower = target / (1 + DELTA)
    upper = target / (1 - DELTA)
    _, leaves = eligible_subtrees(5, 1 << 14)
    simple = prod(
        refined_chain_bound(p, 3) for p in leaves if p not in FORBIDDEN
    ) / (1 - omitted_leaf_tail(14, True, 5))
    assert successor(11, 4) == (43, 4)
    assert successor(11, 10) == (109, 10)
    assert gain(3) * gain(11) * chain_bound(109) * simple < lower

    options = {}
    for p, tree in subtrees(CUTOFF).items():
        labels = tree.labels
        if p in (3, 11) or labels & FORBIDDEN:
            continue
        if any(q % 3 != 1 and q not in FORCED for q in labels):
            continue
        subtree_gain = Fraction((1 << tree.span) * 5**tree.charge, p)
        if subtree_gain * prod(gain(q) for q in FORCED - labels) <= upper:
            options[p] = tree

    parents = defaultdict(list)
    caps = {}
    for p in reversed(options):
        multiple = (CUTOFF + p + 1) // p
        multiple += (2 - multiple) % 6
        far = chain_bound(multiple * p - 1)
        caps[p] = gain(p) * max([far] + [caps[r] for r in parents[p]])
        for child in options[p].labels:
            if child != p and child in options and (p + 1) % child == 0:
                parents[child].append(p)

    leaves = [p for p, tree in options.items() if tree.labels == {p}]
    upper_gain = (
        gain(3) * gain(11) * caps[43] * prod(caps[p] for p in leaves)
        / (1 - omitted_leaf_tail(BITS, True, 5))
    )
    assert upper_gain < lower
    print(len(options), 'eligible subtrees; adjusted charge 5 excluded')


if __name__ == '__main__':
    main()
