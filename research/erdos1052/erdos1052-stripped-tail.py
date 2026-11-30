"""Certify exclusions in both remaining branches of the stripped balance."""

import importlib.util
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def load_forest_helpers():
    path = Path(__file__).with_name("erdos1052-fifth-core.py")
    spec = importlib.util.spec_from_file_location("forest_helpers", path)
    forest = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(forest)
    return forest


def exclude_prefix(forest, prefix, omitted):
    unavailable = {43, 67, 83, 257, 331, 661} | omitted
    upper = Fraction(2 * 1186569, 2**21)
    roots = (19,)
    debt, seen = 5, 19
    for q in prefix:
        _, children, charge, _ = next(
            vertex for vertex in forest.sole_core.next_vertices(3, debt, unavailable, roots, seen, q)
            if vertex[0] == q
        )
        upper *= Fraction(q, q + 1)
        roots = tuple(sorted((set(roots) - set(children)) | {q}))
        debt -= charge
        seen = q
    lower = upper * Fraction(2**128, 2**128 + 1)

    @lru_cache(maxsize=131072)
    def chain_cap(p, depth):
        standard = Fraction(2, p - 1)
        if depth == 0:
            return standard
        # Other than 2*p-1, the next parent is at least 4*p-1.
        parent = 2 * p - 1
        after = Fraction(2, 4 * p - 2)
        if parent not in unavailable and forest.could_be_prime(parent):
            after = max(after, chain_cap(parent, depth - 1))
        return min(standard, Fraction(1, p) + after)

    def tail(roots, debt, cutoff):
        limit = 4 * cutoff
        floor = Fraction(2, limit)
        prices = dict.fromkeys(roots, floor)
        charge_price = floor
        for p, children, charge, _ in forest.sole_core.next_vertices(3, debt, unavailable, roots, cutoff, limit):
            tokens = len(children) + charge
            if tokens == 0 or Fraction(2, (p - 1) * tokens) <= floor:
                continue
            unit_cost = chain_cap(p, 2) / tokens
            for q in children:
                prices[q] = max(prices[q], unit_cost)
            if charge:
                charge_price = max(charge_price, unit_cost)
        return sum(prices.values()) + debt * charge_price + forest.mersenne_tail(cutoff)

    stack = [(seen, Fraction(1), roots, debt)]
    visited = greatest_horizon = 0
    while stack:
        seen, weight, roots, debt = stack.pop()
        visited += 1
        assert visited <= 2_000_000 and weight < lower, (visited, seen, weight)
        deficit = 1 - weight / lower
        cutoff = max(seen, int(weight / (upper - weight)))
        if tail(roots, debt, cutoff) < deficit:
            continue

        coefficient = 2 * (len(roots) + debt)
        horizon = max(cutoff + 1, int(Fraction(coefficient + 8) / deficit) + 1)
        assert Fraction(coefficient, horizon) + forest.mersenne_tail(horizon) < deficit
        lo = cutoff
        for _ in range(3):
            mid = (lo + horizon) // 2
            if mid <= lo:
                break
            if tail(roots, debt, mid) < deficit:
                horizon = mid
            else:
                lo = mid
        assert horizon < 2**127, (visited, horizon)
        greatest_horizon = max(greatest_horizon, horizon)

        for p, children, charge, _ in forest.sole_core.next_vertices(
            3, debt, unavailable, roots, cutoff, horizon
        ):
            next_roots = tuple(sorted((set(roots) - set(children)) | {p}))
            stack.append((p, weight * Fraction(p + 1, p), next_roots, debt - charge))
    return visited, greatest_horizon


def verify():
    forest = load_forest_helpers()
    cases = (
        ((31, 37, 53), set(), (46_318, 136_905_458_591_500_685)),
        ((31, 37, 61), set(), (79_005, 186_901_219_824_021_047)),
        ((23,), {31}, (58_220, 2_952_024_702_753_598_982)),
        ((31, 37, 47), {53, 61, 71}, (21, 489)),
        ((31, 37, 47), {53, 61, 73}, (17, 498)),
        ((31, 37, 47, 53), set(), (51_675, 203_698_959_566_851_804)),
        ((31, 37, 47, 61), {71, 73}, (48, 1_819)),
        ((31, 37, 47, 71, 73), {127}, (21, 2_466)),
    )
    for prefix, omitted, expected in cases:
        count, horizon = exclude_prefix(forest, prefix, omitted)
        assert (count, horizon) == expected
        print(f"Excluded prefix {prefix} with omissions {sorted(omitted)} in {count:,} states, "
              f"maximum horizon {horizon:,}.", flush=True)


if __name__ == "__main__":
    verify()
