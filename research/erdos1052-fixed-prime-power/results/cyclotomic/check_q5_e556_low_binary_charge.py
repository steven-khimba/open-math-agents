"""Verify low binary-charge exclusions for repeated part 5^556."""

from bisect import bisect_left
from fractions import Fraction
from math import gcd, isqrt
from typing import NamedTuple


CORE_EXPONENT = 556
CUTOFF = 1 << 18
PRIMITIVE_CUTOFF = 1 << 20
FORCED_CORE = {79, 157, 313}
POWERS = [5**j for j in range(CORE_EXPONENT + 1)]
PRIMITIVE = (POWERS[CORE_EXPONENT] + 1) // 626


class Subtree(NamedTuple):
    labels: frozenset
    span: int
    charge: int


def smallest_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] == p:
            for n in range(p * p, limit + 1, p):
                if factors[n] == n:
                    factors[n] = p
    return factors


def subtrees(cutoff):
    factor = smallest_factors(cutoff + 1)
    roots = {}
    for p in range(3, cutoff + 1, 2):
        if p in FORCED_CORE or p == 5 or factor[p] != p:
            continue
        shift = p + 1
        span = (shift & -shift).bit_length() - 1
        shift >>= span
        charge = 0
        while shift % 5 == 0:
            shift //= 5
            charge += 1
        children = []
        while shift > 1:
            child = factor[shift]
            shift //= child
            children.append(child)
        labels = {p}
        for child in children:
            if child not in roots or labels & roots[child].labels:
                break
            child_tree = roots[child]
            labels.update(child_tree.labels)
            span += child_tree.span
            charge += child_tree.charge
        else:
            roots[p] = Subtree(frozenset(labels), span, charge)
    return roots


def check_cut(charge, roots, cutoff=CUTOFF, require_three=False):
    span = (5**charge).bit_length() - 1 - 6
    target = Fraction((1 << (span + 7)) * 313, 5**charge * 320)
    target /= 1 + Fraction(1, 5**CORE_EXPONENT)
    options = [
        (p, tree.labels, tree.span, Fraction((1 << tree.span) * 5**tree.charge, p))
        for p, tree in roots.items() if tree.span <= span - 2
    ]
    ordinary_cap = Fraction(cutoff + 1, cutoff)
    primitive_cap = Fraction(PRIMITIVE_CUTOFF + 1, PRIMITIVE_CUTOFF)**2
    tail = [Fraction(0), Fraction(0)] + [
        primitive_cap * ordinary_cap**(remaining - 2)
        for remaining in range(2, span + 1)
    ]
    visited = 0
    survivors = []

    def search(choices, initial_roots, initial_labels, initial_span, initial_gain):
        nonlocal visited
        cost_options = [
            [j for j, (_, _, cost, _) in enumerate(choices) if cost <= budget - 2]
            for budget in range(initial_span + 1)
        ]

        def visit(index, used, budget, gain, cut):
            nonlocal visited
            visited += 1
            if gain >= target:
                return
            if gain * tail[budget] >= target:
                survivors.append((cut, gain))
            eligible = cost_options[budget]
            for offset in range(bisect_left(eligible, index), len(eligible)):
                j = eligible[offset]
                p, labels, cost, increase = choices[j]
                if not used & labels:
                    visit(j + 1, used | labels, budget - cost, gain * increase, (*cut, p))

        visit(0, initial_labels, initial_span, initial_gain, initial_roots)

    if require_three:
        # Exactly one complete low subtree contains 3.
        ordinary = [row for row in options if 3 not in row[1]]
        for p, labels, cost, gain in options:
            if 3 not in labels or gain >= target:
                continue
            available = [
                row for row in ordinary
                if row[2] <= span - cost - 2
                and not labels & row[1]
                and row[3] * gain < target
            ]
            search(available, (p,), labels, span - cost, gain)
    else:
        search(options, (), frozenset(), span, Fraction(1))

    completions = 0
    tail_nodes = 0
    for cut, gain in survivors:
        paid_span = sum(roots[p].span for p in cut)
        paid_charge = sum(roots[p].charge for p in cut)
        count, nodes = complete(
            cut, span - paid_span, CORE_EXPONENT - charge - 1 - paid_charge,
            target / gain, cutoff,
        )
        completions += count
        tail_nodes += nodes
    print(charge, span, len(options), visited, len(survivors), tail_nodes, completions)
    assert completions == 0


def could_be_prime(label):
    return (
        all(label % p for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31))
        and pow(2, label - 1, label) == 1
    )


def positive_tail_screen():
    """Return the exact reciprocal cap after the supplier of 3 is paid."""
    from bisect import bisect_right
    from check_q5_s2_exact_core import (
        LEAF_SIEVE_LIMIT, TAIL_SCALE, ceil_ratio, leaf_sieve, leaf_tail_scaled,
    )

    def can_complete(lower, frontier, target):
        if 3 in frontier:
            return True
        if lower >= LEAF_SIEVE_LIMIT:
            reciprocal = leaf_tail_scaled(lower)
        else:
            labels, suffix = leaf_sieve()
            reciprocal = suffix[bisect_right(labels, lower)]
        for p in frontier:
            multiplier = ceil_ratio(lower + 2, p)
            residue = 4 if p % 3 == 2 else 2
            multiplier += (residue - multiplier) % 6
            for _ in range(8):
                if could_be_prime(multiplier * p - 1):
                    break
                multiplier += 6
            reciprocal += ceil_ratio(2 * TAIL_SCALE, multiplier * p - 2)
        return 1 - 1 / target <= Fraction(reciprocal, TAIL_SCALE)

    return can_complete


def maximum_exponent(initial_paid, span):
    paid = initial_paid
    for count in range(span, 0, -1):
        margin = 0
        while 5**(margin + 1) <= count:
            margin += 1
        paid = 2 * paid + margin
    return paid


def complete(initial_roots, initial_span, initial_charge, initial_gain, cutoff, screen=None):
    visited = 0
    completions = 0

    def visit(last, frontier, span, charge, target, terminal_count):
        nonlocal visited, completions
        visited += 1
        if span == 0:
            completions += int(
                charge == 0 and target == 1 and not frontier and terminal_count >= 2
            )
            return
        if charge < 0 or terminal_count + span < 2 or target <= 1:
            return

        difference = target.numerator - target.denominator
        lower = max(last, (target.denominator - 1) // difference)
        upper = span * target.numerator // difference
        if upper <= lower:
            return
        terminal_debt = max(0, 2 - terminal_count)
        bound = (
            Fraction(PRIMITIVE_CUTOFF + 1, PRIMITIVE_CUTOFF)**terminal_debt
            * Fraction(lower + 2, lower + 1)**(span - terminal_debt)
        )
        if target > bound:
            return
        if screen is not None:
            if not screen(lower, frontier, target):
                return
            if maximum_exponent(CORE_EXPONENT - charge, span) < CORE_EXPONENT:
                return

        child_sets = [(1, frozenset())]
        for child in frontier:
            child_sets.extend(
                (product * child, children | {child})
                for product, children in tuple(child_sets)
                if 2 * product * child - 1 <= upper
            )
        for product, children in child_sets:
            retained = frontier - children
            for cost in range(1, span + 1):
                shift = product << cost
                if shift - 1 > upper:
                    break
                for local_charge in range(charge + 1):
                    label = POWERS[local_charge] * shift - 1
                    if label > upper:
                        break
                    if label <= lower or not could_be_prime(label):
                        continue
                    terminal = PRIMITIVE % label == 0
                    following = retained if terminal else retained | {label}
                    visit(
                        label, following, span - cost, charge - local_charge,
                        target * Fraction(label, label + 1), terminal_count + terminal,
                    )

    visit(cutoff, frozenset(initial_roots), initial_span, initial_charge, initial_gain, 0)
    return completions, visited



def main():
    assert gcd(2, PRIMITIVE) == 1 and pow(2, PRIMITIVE - 1, PRIMITIVE) != 1
    assert pow(5, CORE_EXPONENT, 313**2) != 313**2 - 1
    for possible_root in range(1113, PRIMITIVE_CUTOFF + 1, 1112):
        assert PRIMITIVE % possible_root
    assert (5**2).bit_length() - 1 < 6
    roots = subtrees(CUTOFF)
    print('charge, residual span, subtrees, cut states, cut survivors, tail states, completions')
    for charge in range(3, 13):
        check_cut(charge, roots)
    check_cut(14, roots, require_three=True)
    smaller = 1 << 16
    check_cut(17, subtrees(smaller), cutoff=smaller, require_three=True)


if __name__ == '__main__':
    main()
