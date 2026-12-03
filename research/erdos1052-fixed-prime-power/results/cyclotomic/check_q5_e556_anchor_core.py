"""Enumerate required-leaf core cuts at repeated part 5^556."""

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_e556_low_binary_charge import (
    CORE_EXPONENT,
    FORCED_CORE,
    POWERS,
    PRIMITIVE,
    PRIMITIVE_CUTOFF,
    complete,
    positive_tail_screen,
    subtrees,
)
from check_q5_odd import refined_chain_bound


BITS = 14
CUTOFF = 1 << BITS
DELTA = Fraction(1, 2**760)


def normalized(j):
    power = POWERS[j]
    return Fraction(power, 1 << (power.bit_length() - 1))


def positive_catalog():
    roots, leaves = eligible_subtrees(5, CUTOFF)
    return roots, {p: 1 << index for index, p in enumerate(leaves)}


def mixed_catalog(forbidden, supplier=None, arm=None):
    roots = {
        p: tree for p, tree in subtrees(CUTOFF).items()
        if not tree.labels & forbidden
    }
    if supplier is not None:
        roots = {
            p: tree for p, tree in roots.items()
            if p != 3 and all(q % 3 == 1 or q in (3, supplier) for q in tree.labels)
            and (arm is None or 3 not in tree.labels or arm in tree.labels)
        }
    leaves = [3] if supplier is not None else []
    leaves += [p for p, tree in roots.items() if tree.labels == {p}]
    identities = {p: 1 << index for index, p in enumerate(leaves)}
    return {
        p: (sum(identities[q] for q in tree.labels if q in identities), tree.charge, tree.span)
        for p, tree in roots.items()
    }, identities


def check_core(
    charge, required, forbidden, positive, supplier=None, arm=None, cut_consumer=None,
):
    if positive:
        roots, identities = positive_catalog()
    else:
        roots, identities = mixed_catalog(forbidden, supplier, arm)
    screen = positive_tail_screen() if supplier is not None and cut_consumer is None else None
    remaining_span = POWERS[charge].bit_length() - 1 - 6
    target = Fraction((1 << (remaining_span + 7)) * 313, POWERS[charge] * 320)
    target /= 1 + Fraction(1, POWERS[CORE_EXPONENT])
    ordinary_cap = Fraction(CUTOFF + 1, CUTOFF)
    primitive_cap = Fraction(PRIMITIVE_CUTOFF + 1, PRIMITIVE_CUTOFF)**2
    tail = [Fraction(0), Fraction(0)] + [
        primitive_cap * ordinary_cap**(remaining - 2)
        for remaining in range(2, remaining_span + 1)
    ]
    blocked = sum(identities[p] for p in forbidden if p in identities)
    mandatory = sum(identities[p] for p in required)
    menu = defaultdict(list)

    for p, (mask, cost, span) in roots.items():
        if p in FORCED_CORE or mask & blocked or span > remaining_span - 2:
            continue
        gain = Fraction((1 << span) * POWERS[cost], p)
        if gain >= target:
            continue
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            menu[bit].append((p, mask, cost, span, gain))
            remaining ^= bit

    @cache
    def greatest(active, budget):
        if not active:
            return Fraction(1)
        bit = active & -active
        best = Fraction(0) if bit & mandatory else greatest(active ^ bit, budget)
        for _, mask, _, span, gain in menu[bit]:
            if span <= budget - 2 and mask & active == mask:
                best = max(best, gain * greatest(active ^ mask, budget - span))
        return best

    visits = 0
    cuts = 0
    continuations = 0

    def visit(active, span, charge_left, gain, frontier):
        nonlocal visits, cuts, continuations
        visits += 1
        if gain >= target or gain * greatest(active, span) * tail[span] < target:
            return
        if not active:
            cuts += 1
            if cut_consumer is not None:
                cut_consumer(frontier, span, charge_left, target / gain)
                return
            completions, states = complete(frontier, span, charge_left, target / gain, CUTOFF, screen=screen)
            continuations += states
            assert completions == 0
            return
        bit = active & -active
        for p, mask, cost, consumed, increase in menu[bit]:
            if consumed <= span - 2 and cost <= charge_left and mask & active == mask:
                visit(
                    active ^ mask, span - consumed, charge_left - cost,
                    gain * increase, (*frontier, p),
                )
        if not bit & mandatory:
            visit(active ^ bit, span, charge_left, gain, frontier)

    active = ((1 << len(identities)) - 1) ^ blocked
    visit(active, remaining_span, CORE_EXPONENT - charge - 1, Fraction(1), ())
    mode = 'positive' if positive else 'core 3'
    print(charge, mode, sorted(required), sorted(forbidden), visits, cuts, continuations, 0)
    return visits, cuts, continuations


def check_ownership():
    _, leaves = eligible_subtrees(5, CUTOFF)
    fresh = 1 / (1 - omitted_leaf_tail(BITS, True, 5))
    caps = {p: refined_chain_bound(p, 3) for p in leaves}

    def cap(forbidden):
        result = fresh
        for p, factor in caps.items():
            if p not in forbidden:
                result *= factor
        return result

    core_correction = 1 + Fraction(1, POWERS[CORE_EXPONENT])

    def core_gain(charge):
        return 2 / (normalized(charge) * core_correction)

    fixed = Fraction(320, 313)
    assert core_gain(18) < Fraction(4, 3)
    assert core_gain(18) < fixed * Fraction(8, 7)
    for p in (19, 31):
        assert fixed * cap({7, 79, p}) < core_gain(18)
    for p in (7, 19, 31):
        assert fixed * cap({79, p}) < core_gain(20)
    assert core_gain(21) < Fraction(4, 3)
    assert core_gain(24) < Fraction(4, 3)
    no_seven = fresh
    for p in leaves:
        if p not in {7, 79}:
            no_seven *= refined_chain_bound(p, 4)
    assert fixed * no_seven < core_gain(24)
    assert core_gain(24) < fixed * Fraction(8, 7) * Fraction(20, 19)

    pairs = [
        (u, v) for u in range(1, 20) for v in range(u, 21 - u)
        if normalized(u) * normalized(v) <= normalized(20) * (1 + DELTA)**2
    ]
    assert pairs == [(1, 19), (4, 16), (7, 13), (10, 10)]
    for u, v in pairs:
        assert normalized(v) / (1 + DELTA) > cap({7, 19, 79})
        if u != v:
            assert normalized(u) / (1 + DELTA) > cap({7, 79})


def main():
    check_ownership()
    assert gcd(2, PRIMITIVE) == 1 and pow(2, PRIMITIVE - 1, PRIMITIVE) != 1
    assert pow(5, CORE_EXPONENT, 313**2) != 313**2 - 1
    for possible_root in range(1113, PRIMITIVE_CUTOFF + 1, 1112):
        assert PRIMITIVE % possible_root
    parser = ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--charge23', action='store_true', help='replay the longer charge-23 cut')
    modes.add_argument('--charge24', action='store_true', help='replay the longer charge-24 cut')
    args = parser.parse_args()
    print('charge, mode, mandatory leaves, forbidden labels, cut states, cuts, tail states, completions')
    if args.charge23:
        assert check_core(
            23, {3}, {7, 19, 31, 43, 79}, positive=False, supplier=11
        ) == (41018, 6765, 6472273)
        return
    if args.charge24:
        assert check_core(24, {7}, {19, 79}, positive=True) == (19639, 4744, 8735192)
        return
    assert check_core(18, {19, 31}, {7, 79}, positive=True) == (32309, 2091, 131296)
    assert check_core(20, {7, 19, 31}, {79}, positive=True) == (24165, 861, 45628)
    assert check_core(20, {3}, {7, 19, 79}, positive=False) == (76835, 7153, 750672)


if __name__ == '__main__':
    main()
