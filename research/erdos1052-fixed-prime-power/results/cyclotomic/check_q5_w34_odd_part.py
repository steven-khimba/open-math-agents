"""Exact exclusions for the odd part in the high binary charge-34 lane."""

from ast import literal_eval
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod
from pathlib import Path

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_frontier_paths import tail_bounds
from check_q5_odd import refined_chain_bound


Q = 5
CHARGE = 34
DELTA = Fraction(1, 2**8192)
TERMINAL_ERROR = 1 + Fraction(1, 32769)
CORE_LEAVES = {79, 127, 199}
BINARY_LEAVES = {7, 19, 31, 499}
GAINS = {
    j: Fraction(Q**j, 1 << ((Q**j).bit_length() - 1))
    for j in range(1, CHARGE + 1)
}


def check_core_projection():
    core_cuts = []
    output = Path(__file__).with_name('q5-projected-core-cuts.out')
    for line in output.read_text().splitlines():
        if line.startswith('cut 34 '):
            terminal, frontier = literal_eval(
                line.removeprefix('cut 34 ').replace(') (', '), (', 1)
            )
            assert terminal == (313,)
            core_cuts.append(terminal + frontier)
    assert len(core_cuts) == 14
    roots, leaves = eligible_subtrees(Q, 1 << 14)
    required_mask = sum(1 << leaves.index(p) for p in CORE_LEAVES)
    for cut in core_cuts:
        used = 0
        for p in cut:
            assert used & roots[p][0] == 0
            used |= roots[p][0]
        assert used & required_mask == required_mask


def possible_allocations(packet_count):
    bits = 9
    leaves = [p for p in eligible_subtrees(Q, 1 << bits)[1] if p not in CORE_LEAVES]
    assert set(leaves) == BINARY_LEAVES
    fresh_cap = 1 / (1 - omitted_leaf_tail(bits, True, Q))
    floors = {p: Fraction(p + 1, p) for p in leaves}
    caps = {p: refined_chain_bound(p, 3) for p in leaves}
    charge_lists = []
    for other in product(range(1, CHARGE + 1), repeat=packet_count - 1):
        if sum(other) >= CHARGE or tuple(sorted(other)) != other:
            continue
        charges = (CHARGE - sum(other), *other)
        if GAINS[charges[0]] > Fraction(4, 3):
            if prod(GAINS[j] for j in charges) == GAINS[CHARGE]:
                charge_lists.append(charges)

    survivors = []
    states = 0
    for charges in charge_lists:
        low = [GAINS[j] / (1 + DELTA) for j in charges]
        high = [GAINS[j] / (1 - DELTA) for j in charges]
        for owners in product(range(packet_count), repeat=len(leaves)):
            states += 1
            floor = [Fraction(4, 3)] + [Fraction(1)] * (packet_count - 1)
            cap = [Fraction(4, 3) * TERMINAL_ERROR * fresh_cap]
            cap += [fresh_cap] * (packet_count - 1)
            for p, owner in zip(leaves, owners):
                floor[owner] *= floors[p]
                cap[owner] *= caps[p]
            if all(f <= h and c >= l for f, h, c, l in zip(floor, high, cap, low)):
                split = tuple(
                    tuple(p for p, owner in zip(leaves, owners) if owner == index)
                    for index in range(packet_count)
                )
                survivors.append((charges, split))
    print(packet_count, leaves, len(charge_lists), states, len(survivors), survivors)
    return survivors


def check_other_packet(charge, required):
    bits = 14
    cutoff = 1 << bits
    roots, leaves = eligible_subtrees(Q, cutoff)
    (fresh, tails), compatible = tail_bounds(bits, bits + 2, True)
    terminal = {p: 1 << i for i, p in enumerate(roots)}
    target = GAINS[charge] / (1 + DELTA)
    ceiling = GAINS[charge] / (1 - DELTA)
    disallowed = CORE_LEAVES | (BINARY_LEAVES - required)
    forbidden = sum(1 << leaves.index(p) for p in disallowed)
    mandatory = sum(1 << leaves.index(p) for p in required)
    allowed = ((1 << len(leaves)) - 1) ^ forbidden
    options = defaultdict(list)

    for p, (mask, cost, span) in roots.items():
        if mask & forbidden or cost > charge:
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

    def visit(active, budget, gain, frontier, path_loss):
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
            return
        bit = active & -active
        for mask, cost, subtree_gain, p in options[bit]:
            if mask & active == mask and cost <= budget:
                visit(
                    active ^ mask, budget - cost, gain * subtree_gain,
                    frontier | terminal[p], path_loss + tails[p],
                )
        if not bit & mandatory:
            visit(active ^ bit, budget, gain, frontier, path_loss)

    visit(allowed, charge, Fraction(1), 0, Fraction(0))
    print(bits, charge, 'other', sorted(required), nodes, survivors)
    assert survivors == 0


check_core_projection()
assert possible_allocations(2) == [
    ((33, 1), ((19, 31, 499), (7,))),
    ((33, 1), ((19, 31), (7, 499))),
    ((24, 10), ((7,), (19, 31, 499))),
    ((12, 22), ((7, 19), (31, 499))),
]
assert possible_allocations(3) == [
    ((11, 1, 22), ((19,), (7,), (31, 499))),
]
for charge, required in [(1, {7}), (1, {7, 499}), (10, {19, 31, 499})]:
    check_other_packet(charge, required)
