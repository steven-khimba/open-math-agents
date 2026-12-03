from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import prod

from check_neutral_chain_interval import (
    MAX_DEPTH,
    TRIAL_PRIMES,
    interval_counts,
    is_prime,
    mantissa_intervals,
    merge,
)


@dataclass(frozen=True)
class Profile:
    span: int
    charge: int
    leaves: frozenset
    vertices: frozenset
    exceptions: int


def odd_children(p, q):
    even = (p + 1) & -(p + 1)
    odd = (p + 1) // even
    charge = 0
    while odd % q == 0:
        odd //= q
        charge += 1
    children = []
    for divisor in TRIAL_PRIMES:
        if divisor * divisor > odd:
            break
        if odd % divisor:
            continue
        odd //= divisor
        if odd % divisor == 0:
            return None
        children.append(divisor)
    if odd > 1:
        children.append(odd)
    return (even.bit_length() - 1, charge, tuple(children))


def pure_continuation_intervals(q, p, depth, denominator):
    cells = [(p - 1, p)]
    for _ in range(depth):
        refined = []
        for lower, upper in cells:
            for label in range(2 * lower + 1, 2 * upper + 1):
                if label % 2 and (label % 3 != 1 or label == q or not is_prime(label)):
                    continue
                if refined and refined[-1][1] == label - 1:
                    refined[-1] = (refined[-1][0], label)
                else:
                    refined.append((label - 1, label))
        cells = refined
    return tuple((Fraction(lo, denominator), Fraction(hi, denominator)) for lo, hi in cells)


def special_components(q, w, depth, high_cutoff, budget):
    maximum_label = budget * 2**high_cutoff + 1
    assert maximum_label < 2**MAX_DEPTH

    @cache
    def profile(p):
        if p == q or p % 3 != 1:
            return None
        shift = odd_children(p, q)
        if shift is None:
            return None
        span, charge, children = shift
        exceptions = int(bool(charge) or len(children) >= 2)
        leaves = {span} if not children and not charge else set()
        vertices = {p}
        for child in children:
            subtree = profile(child)
            if subtree is None or vertices & subtree.vertices:
                return None
            span += subtree.span
            charge += subtree.charge
            leaves.update(subtree.leaves)
            vertices.update(subtree.vertices)
            exceptions += subtree.exceptions
        if exceptions > budget or charge > w:
            return None
        return Profile(span, charge, frozenset(leaves), frozenset(vertices), exceptions)

    possible = []
    for p in range(7, maximum_label + 1, 6):
        if p == q or not is_prime(p):
            continue
        shift = odd_children(p, q)
        if shift is None or (not shift[1] and len(shift[2]) < 2):
            continue
        subtree = profile(p)
        if subtree is None:
            continue
        extra_depth = max(0, depth - p.bit_length() + 1)
        denominator = 2 ** (subtree.span + extra_depth) * q ** subtree.charge
        intervals = pure_continuation_intervals(q, p, extra_depth, denominator)
        possible.append((p, subtree, intervals))
    return possible


def feasible_special_roots(q, w, depth, high_cutoff, budget):
    assert q != 3 and budget > 0 and depth < MAX_DEPTH
    power = q**w
    target = Fraction(2 ** (power.bit_length() - 1), power)
    target_ceiling = target / (1 - Fraction(1, 2 ** (high_cutoff - 3)))
    neutral_exponents = [
        k for k in range(3, high_cutoff)
        if 2**k - 1 != q and is_prime(2**k - 1)
    ]
    first_bounds = {k: 1 - Fraction(1, 2 ** (k - 1)) for k in neutral_exponents}
    neutral_options = {
        k: [(Fraction(1), Fraction(1))]
        + mantissa_intervals(q, k, depth, isolated_three=True)
        for k in neutral_exponents
    }
    assert interval_counts(q, w, depth, high_cutoff, isolated_three=True)[-1] == 0

    def complete(intervals, used_leaves):
        remaining = [k for k in neutral_exponents if k not in used_leaves]
        lower_bound = prod(first_bounds[k] for k in remaining)
        for k in remaining:
            lower_bound /= first_bounds[k]
            intervals = merge(
                (lower * option_lower, upper * option_upper)
                for lower, upper in intervals
                for option_lower, option_upper in neutral_options[k]
                if upper * option_upper >= target
                and lower * option_lower * lower_bound <= target_ceiling
            )
            if not intervals:
                return False
        return any(lo <= target_ceiling and hi >= target for lo, hi in intervals)

    available = special_components(q, w, depth, high_cutoff, budget)
    survivors = []

    def visit(start, roots, vertices, leaves, intervals, charge_left, exceptions_left):
        if roots and complete(intervals, leaves):
            survivors.append(roots)
        if not exceptions_left:
            return
        for index in range(start, len(available)):
            p, subtree, special_intervals = available[index]
            if subtree.exceptions > exceptions_left or subtree.charge > charge_left:
                continue
            if vertices & subtree.vertices:
                continue
            updated = merge(
                (lo * special_lo, hi * special_hi)
                for lo, hi in intervals
                for special_lo, special_hi in special_intervals
                if hi * special_hi >= target
            )
            if updated:
                visit(
                    index + 1, (*roots, p), vertices | subtree.vertices, leaves | subtree.leaves,
                    updated, charge_left - subtree.charge, exceptions_left - subtree.exceptions,
                )

    visit(0, (), frozenset(), frozenset(), [(Fraction(3, 4), Fraction(3, 4))], w, budget)
    return len(available), sorted(survivors)


CERTIFIED_ROWS = [
    (53, 78, 22, 18, 1, 35, []),
    (53, 78, 22, 18, 2, 67, []),
    (53, 78, 24, 18, 3, 74, []),
    (53, 78, 26, 18, 4, 83, []),
    (17, 31, 16, 11, 1, 8, [(67,), (271,)]),
    (17, 31, 20, 13, 1, 12, [(67,)]),
    (53, 82, 30, 22, 1, 89, [(1483,), (3391,), (13567,), (430783,), (1438207,)]),
]


if __name__ == "__main__":
    assert [k for k in range(2, 29) if is_prime(2**k - 1)] == [2, 3, 5, 7, 13, 17, 19]
    power = 53**78
    assert Fraction(power, 2 ** (power.bit_length() - 1)) < Fraction(7, 4)
    assert (2**20 + 1) * Fraction(7, 4) < 2**21
    assert Fraction(372, 2**28) < Fraction(1, 2**19)
    assert 1 + Fraction(5, 8) + Fraction(1, 8) + Fraction(3, 16) < 2
    for q, w, depth, high_cutoff, budget, expected_count, expected in CERTIFIED_ROWS:
        count, survivors = feasible_special_roots(q, w, depth, high_cutoff, budget)
        assert count == expected_count and survivors == expected, (q, w, budget, count, survivors)
        print(q, w, depth, high_cutoff, budget, count, survivors, flush=True)
