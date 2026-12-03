"""Restrict binary charge 18 in the height-one branch at e=556."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_frontier_paths import tail_bounds
from check_q5_odd import refined_chain_bound


Q = 5
DELTA = Fraction(1, 2**760)
CORE_LEAVES = {19, 31, 79}


def normalized_gain(j):
    power = 5**j
    return Fraction(power, 1 << (power.bit_length() - 1))


def check_regular_packet(
    adjusted, divided, forbidden_leaves=CORE_LEAVES, required_leaves=frozenset({7}),
    collect_masks=False, bits=14, required_ancestry=None,
):
    charge = adjusted - divided
    cutoff = 1 << bits
    roots, leaves = eligible_subtrees(Q, cutoff)
    (fresh, tails), compatible = tail_bounds(bits, bits + 2, True)
    terminal = {p: 1 << i for i, p in enumerate(roots)}
    target = normalized_gain(adjusted) / (1 + DELTA)
    ceiling = normalized_gain(adjusted) / (1 - DELTA)
    forbidden = sum(1 << leaves.index(p) for p in forbidden_leaves)
    mandatory = sum(1 << leaves.index(p) for p in required_leaves)
    allowed = ((1 << len(leaves)) - 1) ^ forbidden
    options = defaultdict(list)
    if required_ancestry is not None:
        from check_q5_e556_low_binary_charge import subtrees
        leaf, ancestor = required_ancestry
        leaf_bit = 1 << leaves.index(leaf)
        trees = subtrees(cutoff)

    for p, (mask, cost, span) in roots.items():
        if mask & forbidden or cost > charge:
            continue
        if required_ancestry is not None and mask & leaf_bit and ancestor not in trees[p].labels:
            continue
        gain = Fraction((1 << span) * Q**cost, p)
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            options[bit].append((mask, cost, gain, p))
            remaining ^= bit

    @cache
    def greatest(active, budget):
        if not active:
            return Fraction(1)
        bit = active & -active
        best = Fraction(0) if bit & mandatory else greatest(active ^ bit, budget)
        for mask, cost, gain, _ in options[bit]:
            if mask & active == mask and cost <= budget:
                best = max(best, gain * greatest(active ^ mask, budget - cost))
        return best

    nodes = 0
    survivors = 0
    masks = set()

    def visit(active, budget, gain, frontier, path_loss, used):
        nonlocal nodes, survivors
        nodes += 1
        if gain > ceiling:
            return
        remainder = fresh + path_loss + Fraction(2 * bin(active).count('1'), cutoff)
        if gain * greatest(active, budget) < target * (1 - remainder):
            return
        if not active:
            if gain >= target * (1 - fresh - compatible(frontier)):
                survivors += 1
                if collect_masks:
                    masks.add(used)
            return
        bit = active & -active
        for mask, cost, subtree_gain, p in options[bit]:
            if mask & active == mask and cost <= budget:
                visit(
                    active ^ mask, budget - cost, gain * subtree_gain,
                    frontier | terminal[p], path_loss + tails[p], used | mask,
                )
        if not bit & mandatory:
            visit(active ^ bit, budget, gain, frontier, path_loss, used)

    visit(allowed, charge, Fraction(1), 0, Fraction(0), 0)
    if collect_masks:
        return masks
    print('regular packet', adjusted, charge, nodes, survivors)
    assert survivors == 0



def main():
    charge = 18
    whole = normalized_gain(charge)
    cap_three = Fraction(4, 3)
    _, leaves = eligible_subtrees(Q, 1 << 14)
    fresh = 1 / (1 - omitted_leaf_tail(14, True, Q))
    all_positive = {
        p: refined_chain_bound(p, 3) for p in leaves if p != 79
    }
    pooled = fresh * prod(all_positive.values())
    assert Fraction(320, 313) * pooled * (1 + Fraction(1, 2**3046)) * (
        1 + Fraction(1, 5**556)
    ) < 2
    assert 2 / whole < cap_three

    pairs = [
        (i, j) for i in range(1, charge) for j in range(i, charge - i + 1)
        if normalized_gain(i) * normalized_gain(j) <= whole * (1 + DELTA)**2
    ]
    assert all(
        normalized_gain(i) * normalized_gain(j) * cap_three > whole * (1 + DELTA)**2
        for i, j in pairs
    )
    special_pairs = [
        (ordinary, special)
        for i, j in pairs
        for ordinary, special in ((i, j), (j, i))
        if normalized_gain(special) / (1 - DELTA) >= cap_three
    ]
    assert special_pairs == [(1, 17), (16, 2), (4, 14), (13, 5), (7, 11), (10, 8)]
    positive_cap = fresh * prod(
        value for p, value in all_positive.items() if p not in {7, 19, 31}
    )
    assert all(normalized_gain(ordinary) / (1 + DELTA) > positive_cap for ordinary, _ in special_pairs)
    assert all(normalized_gain(j) / (1 - DELTA) < Fraction(8, 7) for j in (13, 16))
    for adjusted in (1, 4, 7):
        for divided in (False, True):
            check_regular_packet(adjusted, divided)

    supplier = 17
    away_from_small_supplier = (
        cap_three * Fraction(supplier + 1, supplier)
        * (1 + Fraction(2, 4 * supplier - 2)) * positive_cap
    )
    assert away_from_small_supplier < normalized_gain(8) / (1 + DELTA)
    print('remaining adjusted charges: special 8 with supplier 11, regular 10 with leaf 7')


if __name__ == '__main__':
    main()
