"""Exact certificate for the first three primes when the stripped minimum is 31."""

import importlib.util
from fractions import Fraction
from pathlib import Path


def load_forest_helpers():
    path = Path(__file__).with_name("erdos1052-fifth-core.py")
    spec = importlib.util.spec_from_file_location("forest_helpers", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def exclude_case(forest, prefix, roots, omitted):
    scalar = 2**21
    odd_constant = 3**5 * 19 * 257
    assert odd_constant == 1186569
    upper = Fraction(2 * odd_constant, scalar)
    for q in prefix:
        upper *= Fraction(q, q + 1)
    lower = upper * Fraction(2**128, 2**128 + 1)
    unavailable = {3, 43, 67, 83, 257, 331, 661} | omitted
    stack = [(prefix[-1], Fraction(1), roots, 5)]
    visited = greatest_horizon = 0

    while stack:
        seen, abundance, roots, debt = stack.pop()
        visited += 1
        assert abundance < lower, (seen, abundance, roots, debt)
        deficit = 1 - abundance / lower
        cutoff = max(seen, int(abundance / (upper - abundance)))
        coefficient = 2 * (len(roots) + debt)
        horizon = cutoff
        while Fraction(coefficient, horizon) + forest.mersenne_tail(horizon) >= deficit:
            horizon *= 2
            assert horizon <= 100_000, (seen, horizon)
        if horizon == cutoff:
            continue
        greatest_horizon = max(greatest_horizon, horizon)

        for p, children, charge, _ in forest.sole_core.next_vertices(
            3, debt, unavailable, roots, cutoff, horizon
        ):
            next_roots = tuple(sorted([q for q in roots if q not in children] + [p]))
            stack.append((p, abundance * Fraction(p + 1, p), next_roots, debt - charge))

    return visited, greatest_horizon


def verify():
    forest = load_forest_helpers()
    # Strip 31 with successor 32. The remaining odd budget is 3**5 * 19 * 31.
    first = exclude_case(forest, (31,), (19, 31), {37})
    # Strip 37 with successor 2 * 19. Replace 19 with 37 in the odd budget.
    second = exclude_case(forest, (31, 37), (31, 37), {47, 53, 61})
    assert first == (1299, 3004) and second == (130, 1532)
    print(f"Minimum 31 and no 37 excluded in {first[0]:,} states, horizon {first[1]:,}.")
    print(f"Prefix 31, 37 with no 47, 53 or 61 excluded in {second[0]:,} states, horizon {second[1]:,}.")


if __name__ == "__main__":
    verify()
