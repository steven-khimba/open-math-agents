"""Joint cutoff for the first two core-height cases at q=5."""

from ast import literal_eval
from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail


BITS = 14
Q = 5
BINARY_ERROR = (1 + Fraction(1, 2**8192)) * (1 + Fraction(1, 32769))
REQUIRED_ROOT = {1: 13, 2: 313}


def possible_cut(w, core_height, roots, leaves, bits=BITS, binary_error=BINARY_ERROR,
                 tail_bounds=None, core_terminals=None, compatible_tails=None,
                 forbid_binary_leaves=()):
    power = Q**w
    core_span = power.bit_length() - 1
    binary_ceiling = Fraction(power, 1 << core_span)
    core_ceiling = 2 / binary_ceiling
    if binary_ceiling < Fraction(4, 3):
        return False, 0
    height_power = 1 << core_height
    least_core_exponent = height_power * (((w + height_power - 1) // height_power) | 1)
    core_error = 1 + Fraction(1, Q**least_core_exponent)
    cutoff = 1 << bits
    if tail_bounds is None:
        leaf_tail = omitted_leaf_tail(bits, True, Q)
        path_tails = None
    else:
        leaf_tail, path_tails = tail_bounds
    coarse_factor = 1 - leaf_tail - Fraction(2 * len(leaves), cutoff)
    lower_binary = binary_ceiling * coarse_factor / binary_error
    lower_core = core_ceiling * coarse_factor / core_error

    required = (REQUIRED_ROOT[core_height],) if core_terminals is None else core_terminals
    used = required_span = required_charge = 0
    initial_core = Fraction(1)
    seed_product = 1
    for label in required:
        leaf_mask, charge, span = roots[label]
        if used & leaf_mask:
            return False, 0
        used |= leaf_mask
        required_span += span
        required_charge += charge
        seed_product *= label
        initial_core *= Fraction((1 << span) * Q**charge, label)
    if required_span > core_span or initial_core > core_ceiling:
        return False, 0
    entire_core = Q**(w + required_charge) + 1 == 2 * seed_product

    options = defaultdict(list)
    for label, (leaves_mask, charge, span) in roots.items():
        if leaves_mask & used:
            continue
        gain = Fraction((1 << span) * Q**charge, label)
        remaining_bits = leaves_mask
        while remaining_bits:
            bit = remaining_bits & -remaining_bits
            options[bit].append((leaves_mask, charge, span, gain, label))
            remaining_bits ^= bit
    for choices in options.values():
        choices.sort(key=lambda choice: choice[3], reverse=True)

    terminal_bits = {p: 1 << index for index, p in enumerate(roots)} if compatible_tails else {}
    forbidden_binary = sum(1 << leaves.index(p) for p in set(forbid_binary_leaves))

    @cache
    def largest(mask, budget, binary):
        if not mask:
            return Fraction(1)
        leaf = mask & -mask
        best = largest(mask ^ leaf, budget, binary)
        for selected, charge, span, gain, _ in options[leaf]:
            cost = charge if binary else span
            if binary and selected & forbidden_binary:
                continue
            if selected & mask == selected and cost <= budget:
                best = max(best, gain * largest(mask ^ selected, budget - cost, binary))
        return best

    @cache
    def terminal_tail(label):
        if path_tails is not None:
            return path_tails[label]
        multiplier = (cutoff + 1) // label + 1
        multiplier += (2 - multiplier) % 6
        return Fraction(2, multiplier * label - 2)

    nodes = 0

    def visit(mask, charge, span, gain_b, gain_c, paths_b, paths_c, core_frontier, fixed_b, fixed_c):
        nonlocal nodes
        nodes += 1
        if gain_b > binary_ceiling or gain_c > core_ceiling:
            return False
        core_tail = leaf_tail + paths_c
        if core_terminals is not None:
            if span == 0 and (core_frontier or not entire_core):
                return False
            core_tail = min(core_tail, Fraction(span, cutoff + 1))
        if (gain_b * binary_error >= binary_ceiling * (1 - leaf_tail - paths_b)
                and gain_c * core_error >= core_ceiling * (1 - core_tail)):
            accepted = compatible_tails is None
            if not accepted:
                exact_b = leaf_tail + compatible_tails(fixed_b)
                exact_c = min(core_tail, leaf_tail + compatible_tails(fixed_c))
                accepted = (
                    gain_b * binary_error >= binary_ceiling * (1 - exact_b)
                    and gain_c * core_error >= core_ceiling * (1 - exact_c)
                )
            if accepted:
                return True
        if not mask or gain_b * largest(mask, charge, True) < lower_binary:
            return False
        if gain_c * largest(mask, span, False) < lower_core:
            return False
        leaf = mask & -mask
        for chosen, cost, dyadic, gain, label in options[leaf]:
            if chosen & mask != chosen:
                continue
            remaining = mask ^ chosen
            path = terminal_tail(label)
            terminal_bit = terminal_bits.get(label, 0)
            if cost <= charge and not chosen & forbidden_binary and visit(
                remaining, charge - cost, span, gain_b * gain, gain_c, paths_b + path, paths_c,
                core_frontier, fixed_b | terminal_bit, fixed_c,
            ):
                return True
            if dyadic <= span and visit(
                remaining, charge, span - dyadic, gain_b, gain_c * gain, paths_b, paths_c + path,
                True, fixed_b, fixed_c | terminal_bit,
            ):
                return True
        return visit(mask ^ leaf, charge, span, gain_b, gain_c, paths_b, paths_c, core_frontier, fixed_b, fixed_c)

    mask = ((1 << len(leaves)) - 1) ^ used
    initial_core_tail = 0 if tail_bounds is not None or core_terminals is not None else terminal_tail(required[0])
    survives = visit(
        mask, w, core_span - required_span, Fraction(4, 3), initial_core, 0, initial_core_tail, False, 0, 0,
    )
    return survives, nodes


if __name__ == '__main__':
    allocation = Path(__file__).with_name('q5-high-height-allocation.out').read_text().splitlines()
    roots, leaves = eligible_subtrees(Q, 1 << BITS)
    assert (len(roots), len(leaves)) == (167, 14)
    for height in (1, 2):
        prior = next(row for row in allocation if row.startswith(f'core-height-{height} '))
        excluded = set(literal_eval(prior[prior.index('['):])) | {146}
        remains = []
        nodes = 0
        for w in range(1, 181):
            if w in excluded:
                continue
            survives, visits = possible_cut(w, height, roots, leaves)
            nodes += visits
            if survives:
                remains.append(w)
        if height == 1:
            assert remains == [2]
        else:
            assert len(remains) == 48
        new = sorted(set(range(1, 181)) - excluded - set(remains))
        print('core height', height, len(new), 'new exclusions', new, flush=True)
        print('core height', height, nodes, 'nodes; remaining', remains, flush=True)

    refined_bits = 15
    roots, leaves = eligible_subtrees(Q, 1 << refined_bits)
    assert (len(roots), len(leaves)) == (246, 16)
    refined_error = 1 + Fraction(1, 32768)
    assert BINARY_ERROR < refined_error
    assert 95 in remains
    survives, visits = possible_cut(95, 2, roots, leaves, refined_bits, refined_error)
    assert not survives
    print('core height 2 refined cutoff excludes 95;', visits, 'nodes;', len(remains) - 1, 'charges remain')
