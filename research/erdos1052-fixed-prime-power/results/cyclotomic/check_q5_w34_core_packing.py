"""Pack disjoint core subtrees between the two certified q=5, w=34 cuts."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
from typing import NamedTuple

from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_frontier_paths import eligible_subtrees, ordinary_children, tail_bounds
from check_q5_s2_exact_core import FORCED_BINARY, ROWS, projected_groups


SMALL = 2**14
BITS = 20
LARGE = 2**BITS
SCALE = 2**80
W = 34
SPAN = (5**W).bit_length() - 1
T = Fraction(2**(SPAN + 1), 5**W)


class Option(NamedTuple):
    leaves: int
    low: int
    high: int
    span: int
    tail_change: int
    root: int
    consumed: int
    charged: int


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def logarithm_bounds(increment):
    assert 0 <= increment < 1
    square = increment**2
    lower = increment - square/2
    upper = lower + square*increment/3
    return floor(lower*SCALE), ceil(upper*SCALE)


@cache
def vertex_bounds(label):
    return logarithm_bounds(Fraction(1, label))


@cache
def upward_tail(label):
    minimum = (LARGE+1)//label + 1
    minimum += (2-minimum)%6
    return ceil(Fraction(2*SCALE, minimum*label-2))


def pack(roots, mandatory, label_bits, closures, refined_tail, required, current,
         maximum_charged=SPAN, report=None):
    paid = (*required, *current)
    paid_labels = sum(closures[p] for p in paid)
    spare = maximum_charged - sum(
        1 for p, bit in label_bits.items() if paid_labels & bit and (p+1) % 5 == 0
    )
    if spare < 0:
        return 0, 0, 0, [], 1, 0
    span = sum(roots[p][2] for p in paid)
    charge = sum(roots[p][1] for p in paid)
    gain = Fraction((1 << span)*5**charge, prod(paid))
    target_low, target_high = logarithm_bounds(T/gain-1)
    target_low -= ceil(Fraction(SCALE, 5**92))
    fixed_leaves = sum(roots[p][0] for p in required)
    old_frontier = {roots[p][0]: p for p in current}
    baseline = sum(upward_tail(p) for p in current)
    statistics = {p: (0, 0, 0, 0) for p in current}
    options = defaultdict(list)
    all_leaves = 0
    for p, (leaves, _, _) in roots.items():
        if p <= SMALL or leaves & (fixed_leaves | mandatory):
            continue
        children = tuple(ordinary_children(p))
        if any(child not in statistics for child in children):
            continue
        low, high = vertex_bounds(p)
        low += sum(statistics[child][0] for child in children)
        high += sum(statistics[child][1] for child in children)
        local_span = ((p+1) & -(p+1)).bit_length()-1
        cost = local_span + sum(statistics[child][2] for child in children)
        charged = int((p+1) % 5 == 0) + sum(statistics[child][3] for child in children)
        if low > target_high or cost > SPAN-span or charged > spare:
            continue
        statistics[p] = low, high, cost, charged
        consumed = tuple(old for mask, old in old_frontier.items() if mask & leaves)
        change = upward_tail(p) - sum(upward_tail(old) for old in consumed)
        option = Option(leaves, low, high, cost, change, p,
                        sum(label_bits[old] for old in consumed), charged)
        all_leaves |= leaves
        while leaves:
            first = leaves & -leaves
            options[first].append(option)
            leaves ^= first

    @cache
    def biggest(mask, budget, spare):
        if not mask:
            return 0
        first = mask & -mask
        best = biggest(mask ^ first, budget, spare)
        for tree in options[first]:
            if tree.leaves & mask == tree.leaves and tree.span <= budget and tree.charged <= spare:
                rest = biggest(mask ^ tree.leaves, budget-tree.span, spare-tree.charged)
                value = rest + tree.high + tree.tail_change
                best = max(best, value)
        return best

    fresh = ceil(omitted_leaf_tail(BITS, True, 5)*SCALE)
    nodes = survivors = 0
    common = -1

    def visit(mask, budget, lower, upper, tail, seen, frontier, spare):
        nonlocal nodes, survivors, common
        nodes += 1
        if lower > target_high or upper+tail+fresh+biggest(mask, budget, spare) < target_low:
            return
        if not mask:
            span_tail = ceil(Fraction(budget*SCALE, LARGE+1))
            if upper + min(tail+fresh, span_tail, refined_tail(frontier)) < target_low:
                return
            survivors += 1
            common &= seen
            if report is not None:
                report(seen, frontier)
            return
        first = mask & -mask
        for tree in options[first]:
            if tree.leaves & mask == tree.leaves and tree.span <= budget and tree.charged <= spare:
                visit(mask ^ tree.leaves, budget-tree.span, lower+tree.low, upper+tree.high,
                      tail+tree.tail_change, seen | closures[tree.root],
                      (frontier ^ tree.consumed) | label_bits[tree.root], spare-tree.charged)
        visit(mask ^ first, budget, lower, upper, tail, seen, frontier, spare)

    upper_at_start = baseline+fresh+biggest(all_leaves, SPAN-span, spare)
    visit(all_leaves, SPAN-span, 0, 0, baseline, paid_labels,
          sum(label_bits[p] for p in current), spare)
    common_labels = [p for p, bit in label_bits.items() if common != -1 and common & bit]
    return len(statistics)-len(current), nodes, survivors, common_labels, target_low, upper_at_start


def main():
    roots, leaves = eligible_subtrees(5, LARGE)
    mandatory = FORCED_BINARY[W]
    assert [p for p, _, labels in ROWS if not labels & mandatory] == [313]
    mandatory_mask = sum(1 << leaves.index(p) for p in mandatory)
    label_bits = {p: 1 << index for index, p in enumerate(roots)}
    closures = {}
    for p, bit in label_bits.items():
        closures[p] = bit | sum(closures[child] for child in ordinary_children(p))
    (fresh, _), paths = tail_bounds(BITS, BITS+2, True)

    def refined_tail(frontier):
        return ceil((fresh+paths(frontier))*SCALE)

    path = Path(__file__).with_name('q5-projected-core-cuts.out')
    projections = projected_groups(path, W, SMALL)
    expected = (0, 3004, 2454, 12949, 1194, 538, 1067, 1910, 514, 2269, 5743, 1759, 3955, 5046)
    assert len(projections) == len(expected)
    for (required, current), count in zip(projections, expected):
        assert required == (313,)
        options, nodes, survivors, common, lower, upper = pack(
            roots, mandatory_mask, label_bits, closures, refined_tail, required, current,
        )
        assert survivors == count
        if not survivors:
            assert current == (127, 397) and upper < lower
            print('Excluded', current, 'using scaled omitted log upper', upper, 'below lower', lower)
        print(current, options, 'options', nodes, 'nodes', survivors, 'survivors', 'common', common)
    for maximum in (2, 3):
        survivors_by_cut = {}
        for required, current in projections:
            _, _, survivors, _, _, _ = pack(
                roots, mandatory_mask, label_bits, closures, refined_tail, required, current, maximum,
            )
            if survivors:
                survivors_by_cut[current] = survivors
        expected = {} if maximum == 2 else {(127, 8191, 12703): 9, (127, 397, 16381): 2}
        assert survivors_by_cut == expected
        print('At most', maximum, 'charged labels through', LARGE, 'survivors', survivors_by_cut)


if __name__ == '__main__':
    main()
