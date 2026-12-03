"""Exhaustive numerical cuts with isolated ordinary 3 and arbitrary width."""

from array import array
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import isqrt
import sys


def eligible_subtrees(q, cutoff):
    least = array('I', range(cutoff + 2))
    for divisor in range(2, isqrt(cutoff + 1) + 1):
        if least[divisor] != divisor:
            continue
        for multiple in range(divisor * divisor, cutoff + 2, divisor):
            if least[multiple] == multiple:
                least[multiple] = divisor

    roots = {}
    leaves = []
    for p in range(7, cutoff + 1, 6):
        if p == q or least[p] != p:
            continue
        shift = p + 1
        span = (shift & -shift).bit_length() - 1
        shift >>= span
        charge = 0
        while shift % q == 0:
            shift //= q
            charge += 1
        leaf_mask = 0
        while shift > 1:
            child = least[shift]
            shift //= child
            if child not in roots:
                break
            child_mask, child_charge, child_span = roots[child]
            if child_mask & leaf_mask:
                break
            leaf_mask |= child_mask
            charge += child_charge
            span += child_span
        else:
            if leaf_mask == 0:
                leaf_mask = 1 << len(leaves)
                leaves.append(p)
            roots[p] = leaf_mask, charge, span
    return roots, leaves


def reciprocal_tail(q, charge_limit, cutoff_bits, number_of_leaves):
    cutoff = 2 ** cutoff_bits
    # Each terminal can contribute at most one upward path outside the cut.
    tail = Fraction(2 * number_of_leaves, cutoff)
    least_odd_exponent = (cutoff_bits + 1) | 1
    tail += Fraction(8, 3 * (2**least_odd_exponent - 2))
    # A charged leaf's shift has the form 2**b * q**j and is 2 modulo 3.
    for charge in range(1, charge_limit + 1):
        shift = 2 * q**charge
        while shift <= cutoff + 1 or shift % 3 != 2:
            shift *= 2
        tail += Fraction(8, 3 * (shift - 2))
    assert tail < 1
    return tail


def greatest_cut_gain(q, charge_limit, roots, number_of_leaves, ceiling, minimum=None, isolated_three=True):
    options = defaultdict(list)
    for p, (leaf_mask, charge, span) in roots.items():
        if charge > charge_limit:
            continue
        gain = Fraction((1 << span) * q**charge, p)
        bits = leaf_mask
        while bits:
            leaf = bits & -bits
            options[leaf].append((leaf_mask, charge, gain))
            bits ^= leaf
    for choices in options.values():
        choices.sort(key=lambda choice: choice[2], reverse=True)

    @cache
    def upper_bound(mask, charge):
        if not mask:
            return Fraction(1)
        leaf = mask & -mask
        best = upper_bound(mask ^ leaf, charge)
        for chosen, cost, gain in options[leaf]:
            if chosen & mask == chosen and cost <= charge:
                best = max(best, gain * upper_bound(mask ^ chosen, charge - cost))
        return best

    best = Fraction(0)
    nodes = 0

    def visit(mask, charge, gain):
        nonlocal best, nodes
        nodes += 1
        if minimum is not None and best >= minimum:
            return
        if gain > ceiling:
            return
        largest = gain * upper_bound(mask, charge)
        if largest <= best or (minimum is not None and largest < minimum):
            return
        if largest <= ceiling:
            best = largest
            return
        leaf = mask & -mask
        for chosen, cost, additional in options[leaf]:
            if chosen & mask == chosen and cost <= charge:
                visit(mask ^ chosen, charge - cost, gain * additional)
        visit(mask ^ leaf, charge, gain)

    isolated_gain = Fraction(4, 3) if isolated_three else Fraction(1)
    visit((1 << number_of_leaves) - 1, charge_limit, isolated_gain)
    return best, nodes


def finite_factor(height):
    seed_factor = 1 + Fraction(1, 2 ** (2**height))
    deleted_root_factor = 1 + Fraction(1, (1 << (height + 1)) + 1)
    return seed_factor, deleted_root_factor


def cutoff_result(q, charge, cutoff_bits, roots, leaves):
    power = q**charge
    target = Fraction(power, 1 << (power.bit_length() - 1))
    maximum, nodes = greatest_cut_gain(q, charge, roots, len(leaves), target)
    tail = reciprocal_tail(q, charge, cutoff_bits, len(leaves))
    required = target * (1 - tail)
    if maximum >= required:
        return None
    for height in range(2, 22):
        seed, deletion = finite_factor(height)
        if target > seed and maximum * seed * deletion < required:
            return height, nodes, maximum
    return None


if __name__ == '__main__':
    without_three = sys.argv[1:] == ['--without-three']
    assert not sys.argv[1:] or without_three
    cutoff_bits = 20
    tested_height = 16
    error = Fraction(1, 2**128)
    total = 0
    for q in (11, 17, 19, 23, 41, 53):
        roots, leaves = eligible_subtrees(q, 2**cutoff_bits)
        rows = []
        for w in range(1, 181):
            power = q**w
            target = Fraction(power, 1 << (power.bit_length() - 1))
            tail = reciprocal_tail(q, w, cutoff_bits, len(leaves))
            seed, deletion = finite_factor(tested_height)
            if without_three:
                minimum = (target - error) * (1 - tail)
                ceiling = target + error
            elif target <= seed:
                continue
            else:
                minimum = target * (1 - tail) / (seed * deletion)
                ceiling = target
            gain, _ = greatest_cut_gain(q, w, roots, len(leaves), ceiling, minimum, not without_three)
            if gain != 0:
                continue
            rows.append(w)
            if not without_three and (q, w) == (53, 78):
                height, exact_nodes, maximum = cutoff_result(q, w, cutoff_bits, roots, leaves)
                assert height <= tested_height and maximum < minimum
                print('q53 w78', len(roots), 'subtrees', len(leaves), 'leaves', exact_nodes, 'nodes', 'maximum', maximum)
        if q == 53 and not without_three:
            assert 78 in rows
        total += len(rows)
        if without_three:
            print(q, len(rows), 'excluded near-normalized gains without ordinary 3', rows, flush=True)
        else:
            print(q, len(roots), 'subtrees', len(leaves), 'leaves', len(rows), 'excluded charges at height', tested_height, rows, flush=True)
    print(total, 'exact arbitrary-width cutoff exclusions')
