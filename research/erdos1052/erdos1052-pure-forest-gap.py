"""Certify the gap below 2 for pure successor forests and transfer it to UPNs."""

import importlib.util
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path


FOREST_GAP = Fraction(1, 20_000_000_000)
TARGET = 2 - FOREST_GAP
MAX_HORIZON = 6_000_000_000_000
SMALL_BASES = (2, 3, 5, 7, 11, 13, 17)


def load_initial_enumerator():
    path = Path(__file__).with_name("erdos1052-large-repeat-pure-forest.py")
    spec = importlib.util.spec_from_file_location("pure_forest", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@cache
def could_be_prime(n):
    """Reject composites by necessary conditions only. False positives are safe."""
    if n < 2:
        return False
    for base in SMALL_BASES:
        if n % base == 0:
            return n == base

    odd_part = n - 1
    squarings = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        squarings += 1
    for base in SMALL_BASES:
        residue = pow(base, odd_part, n)
        if residue in (1, n - 1):
            continue
        for _ in range(squarings - 1):
            residue = residue * residue % n
            if residue == n - 1:
                break
        else:
            return False
    return True


def next_vertices(roots, seen_through, horizon):
    """Enumerate possible first omitted vertices, with their visible children."""
    for exponent in range((seen_through + 1).bit_length(), (horizon + 1).bit_length()):
        p = (1 << exponent) - 1
        if exponent % 2 and could_be_prime(exponent) and could_be_prime(p):
            yield p, ()

    for size in range(1, len(roots) + 1):
        for children in combinations(roots, size):
            odd_part = prod(children)
            power = max(1, ((seen_through + 1) // odd_part).bit_length())
            successor = odd_part << power
            while successor <= horizon + 1:
                if could_be_prime(successor - 1):
                    yield successor - 1, children
                successor *= 2


def initial_states():
    enum = load_initial_enumerator()
    groups, terminals = enum.pure_trees()
    cutoff = enum.CUTOFF
    first_exponent = (cutoff + 1).bit_length()
    assert first_exponent == 17
    unseen_terminal_log = (2 + Fraction(4, cutoff)) * Fraction(4, 3 * 2**first_exponent)
    for _, weight, vertices, root_count in enum.forests(groups, (1 << len(terminals)) - 1):
        log_bound = unseen_terminal_log + Fraction(2 * root_count, cutoff)
        if weight >= TARGET * (1 - log_bound):
            roots = tuple(sorted(
                p for p in vertices if all((q + 1) % p for q in vertices if q > p)
            ))
            assert len(roots) == root_count
            yield cutoff, weight, roots


def verify():
    stack = list(initial_states())
    initial_count = len(stack)
    visited = 0
    greatest_horizon = 0
    while stack:
        seen_through, weight, roots = stack.pop()
        visited += 1
        assert weight < TARGET, (seen_through, weight, roots)

        deficit = 1 - weight / TARGET
        horizon = int(Fraction(2 * len(roots) + 8) / deficit) + 1
        assert horizon <= MAX_HORIZON, (seen_through, horizon, roots)
        if horizon <= seen_through:
            continue
        greatest_horizon = max(greatest_horizon, horizon)

        for p, children in next_vertices(roots, seen_through, horizon):
            next_weight = weight * Fraction(p + 1, p)
            if next_weight < 2:
                next_roots = tuple(sorted([q for q in roots if q not in children] + [p]))
                stack.append((p, next_weight, next_roots))

    transfer_cutoff = 10**13
    harmonic_budget = Fraction(1, 200_000_000_000)
    transfer_log = (
        Fraction(2 * (transfer_cutoff + 1).bit_length() + 8, transfer_cutoff)
        + (2 + Fraction(4, transfer_cutoff) + Fraction(1, transfer_cutoff + 1)) * harmonic_budget
    )
    assert 1 + harmonic_budget < Fraction(100001, 100000) ** 35
    assert Fraction(transfer_cutoff + 1, transfer_cutoff) ** 35 < 1 + harmonic_budget
    assert TARGET < Fraction(2**65, 2**64 + 1) * (1 - transfer_log)
    print(f"Excluded {visited} states from {initial_count} initial forests.")
    print(f"Largest adaptive horizon: {greatest_horizon}.")


if __name__ == "__main__":
    verify()
