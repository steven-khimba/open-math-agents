"""Filter the w27 core catalogue by ownership in the regular charge-19 packet."""

from collections import Counter

from check_complete_isolated_three_cut import eligible_subtrees
from check_q5_e556_anchor_core import check_core
from check_q5_e556_height_one_charge18 import check_regular_packet
from check_q5_e556_low_binary_charge import subtrees
from check_q5_e556_w27_core_cells import BITS as CORE_BITS, TRACKED


def main():
    bits = 16
    _, leaves = eligible_subtrees(5, 1 << bits)
    options = set()
    for divided in (False, True):
        options.update(check_regular_packet(
            19, divided, {7, 31, 79}, {19}, collect_masks=True,
            bits=bits, required_ancestry=(19, 37),
        ))
    minimal = {
        mask for mask in options
        if not any(other != mask and other & mask == other for other in options)
    }
    assert len(options) == 669 and len(minimal) == 25
    leaf_bits = {p: 1 << i for i, p in enumerate(leaves)}
    eligible_markers = sum(leaf_bits[p] for p in (499, 1249, 1279))
    assert all(mask & eligible_markers for mask in minimal)

    trees = subtrees(1 << CORE_BITS)
    stats = Counter()
    removed = Counter()

    def consume(frontier, span, charge, gain):
        labels = set().union(*(trees[p].labels for p in frontier))
        if {61, 139} <= labels or {61, 223} <= labels:
            return
        if {127, 139, 199, 277, 499} <= labels or not labels & {127, 199}:
            return
        signature = tuple(sorted(labels & TRACKED))
        stats[signature] += 1
        mask = sum(leaf_bits.get(p, 0) for p in labels)
        if all(mask & profile for profile in minimal):
            removed[signature] += 1

    assert check_core(
        27, {7, 31}, {19, 79}, positive=True, cut_consumer=consume,
    ) == (775506, 124665, 0)
    assert sum(stats.values()) == 113706 and sum(removed.values()) == 16119
    print(len(options), len(minimal), sum(removed.values()), sum(stats.values()))
    for signature in sorted(stats):
        print(signature, stats[signature], removed[signature])


if __name__ == '__main__':
    main()
