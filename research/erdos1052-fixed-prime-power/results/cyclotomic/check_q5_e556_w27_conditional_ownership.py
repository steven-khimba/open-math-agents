"""Verify conditional core and binary ownership at charge 27."""

from collections import defaultdict
from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_anchor_core import normalized
from check_q5_e556_low_binary_charge import subtrees
from check_q5_odd import chain_bound, refined_chain_bound, successor


BITS = 18
CUTOFF = 1 << BITS
DELTA = Fraction(1, 2**760)
FIXED_CORE = Fraction(320, 313)


def factor(p):
    return Fraction(p + 1, p)


def path_catalog():
    return {
        p: tree for p, tree in subtrees(CUTOFF).items()
        if all(r % 3 == 1 for r in tree.labels)
    }


def packet_cap(
    base, forced, forbidden, paid_gain, target, paid_descendants=frozenset(),
    negative_root=None,
):
    """Cover each possible continuation by its complete upward paths."""
    options = {}
    for p, tree in base.items():
        labels = tree.labels
        if labels & forbidden:
            continue
        tree_gain = Fraction((1 << tree.span) * 5**tree.charge, p)
        if paid_gain * tree_gain * prod(factor(r) for r in (forced | paid_descendants) - labels) <= target:
            options[p] = tree

    parents = defaultdict(list)
    caps = {}
    for p in reversed(options):
        multiple = (CUTOFF + p + 1) // p
        residue = 4 if p == negative_root else 2
        multiple += (residue - multiple) % 6
        caps[p] = factor(p) * max(
            [chain_bound(multiple * p - 1)] + [caps[r] for r in parents[p]]
        )
        for child in options[p].labels:
            if child != p and child in options and (p + 1) % child == 0:
                parents[child].append(p)

    leaves = [
        p for p, tree in options.items()
        if tree.labels == {p} and p not in forced and p not in paid_descendants
    ]
    return (
        paid_gain * prod(factor(p) for p in paid_descendants)
        * prod(caps[p] for p in set(leaves) | forced)
        / (1 - omitted_leaf_tail(BITS, True, 5))
    )


def main():
    base = path_catalog()
    regular_forbidden = {7, 31, 79, 157, 313}
    core_forbidden = {19, 79, 157, 313}
    regular = lambda extra, j: packet_cap(
        base, {19}, regular_forbidden | extra, Fraction(1), normalized(j) / (1 - DELTA)
    )

    assert regular({37}, 16) < normalized(16) / (1 + DELTA)
    assert regular({127, 199}, 16) < normalized(16) / (1 + DELTA)

    for p in (127, 199):
        assert regular({37, p}, 19) < normalized(19) / (1 + DELTA)
    core_gain = 2 / (normalized(27) * (1 + Fraction(1, 5**556)))
    assert packet_cap(
        base, {7, 31}, core_forbidden | {61, 127, 199}, FIXED_CORE, core_gain
    ) < core_gain

    _, leaves = eligible_subtrees(5, 1 << 14)
    off_path = prod(
        refined_chain_bound(p, 3) for p in leaves if p not in {7, 19, 31, 79, 127, 199}
    ) / (1 - omitted_leaf_tail(14, True, 5))
    assert successor(11, 10) == (109, 10)
    assert successor(11, 16) == (241, 22)
    without_43 = factor(3) * factor(11) * off_path * max(
        refined_chain_bound(109, 3), chain_bound(241)
    )
    assert without_43 < normalized(8) / (1 + DELTA)

    for p in (127, 199):
        assert factor(19) * factor(37) * factor(p) > normalized(19) / (1 - DELTA)
        assert factor(3) * factor(11) * factor(43) * factor(p) > normalized(8) / (1 - DELTA)

    # Once the exact core cells enforce 499 in the core when both
    # 127 and 199 leave it, the regular packet cannot omit 37.
    assert packet_cap(
        base, {19, 127, 199}, regular_forbidden | {37, 499},
        Fraction(1), normalized(19) / (1 - DELTA),
    ) < normalized(19) / (1 + DELTA)

    mixed = {
        p: tree for p, tree in subtrees(CUTOFF).items()
        if p != 3 and all(q % 3 == 1 or q in (3, 11) for q in tree.labels)
    }
    special_forbidden = regular_forbidden | {19, 37, 43, 109}
    for p in (127, 199, 499):
        assert packet_cap(
            mixed, {11}, special_forbidden | {p}, Fraction(1),
            normalized(8) / (1 - DELTA), paid_descendants={3},
            negative_root=11,
        ) < normalized(8) / (1 + DELTA)

    for missing in ({127, 199}, {127, 499}, {199, 499}, {127, 1249}):
        assert packet_cap(
            mixed, {109}, (special_forbidden - {109}) | missing, Fraction(1),
            normalized(8) / (1 - DELTA), paid_descendants={3, 11},
        ) < normalized(8) / (1 + DELTA)
    assert factor(3) * factor(11) * factor(2251) > normalized(11) / (1 - DELTA)

    print('(16,11): regular packet must contain 37 and at least one of 127,199')
    print('(19,8) without regular 37: regular 127/199, core 61, special 43')
    print('(19,8) with core 127/199: regular 37 and special 43')
    print('(19,8) with regular 37 and special 43: 127/199 cannot be binary')
    print('(19,8) without special 43/109: special 127/199/499, incompatible with the core catalog')
    print('(19,8) with special 109: one of 127/199; if only one, also 499; without 127, also 1249')
    print('(16,11): special packet has no other ordinary labels at most 2251')


if __name__ == '__main__':
    main()
