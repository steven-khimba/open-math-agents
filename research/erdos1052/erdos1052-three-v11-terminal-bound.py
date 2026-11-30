"""Exact upper bounds for the abundance beyond the forced 3^11 forest."""

import argparse
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import isqrt, prod


FIXED = (7, 11, 17, 43, 67, 83, 257, 331, 661)
THREE_BUDGET = 6
MINIMUM_ABUNDANCE = Fraction(187353, 131072) * Fraction(2**24, 2**24 + 1)


def prime_sieve(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            start = p * p
            size = (limit - start) // p + 1
            prime[start::p] = bytes(size)
    return prime


def eligible_primes(limit):
    prime = prime_sieve(limit)
    eligible = prime.copy()
    eligible[2] = eligible[3] = 0
    for p in FIXED:
        if p <= limit:
            eligible[p] = 0
        for q in range(p - 1, limit + 1, p):
            eligible[q] = 0
    for p in range(5, isqrt(limit + 1) + 1):
        if prime[p]:
            for q in range(p * p - 1, limit + 1, p * p):
                eligible[q] = 0
    return eligible


def universal_ceiling(q):
    return Fraction(q + 1, q - 1)


def remaining_terminal_leaves(limit):
    eligible = eligible_primes(limit)

    @cache
    def chain_ceiling(q):
        # Every parent is 2kq-1. Beyond the cutoff all its ancestors are
        # covered by the elementary bound on a chain starting at that parent.
        stride = 2 * q
        first_above = stride * ((limit + 1) // stride + 1) - 1
        parent_ceiling = universal_ceiling(first_above)
        for parent in range(stride - 1, limit + 1, stride):
            if eligible[parent]:
                parent_ceiling = max(parent_ceiling, chain_ceiling(parent))
        return Fraction(q + 1, q) * parent_ceiling

    leaves = []
    for charge in range(THREE_BUDGET + 1):
        q_plus_one = 2 * 3**charge
        while q_plus_one - 1 <= limit:
            if eligible[q_plus_one - 1]:
                q = q_plus_one - 1
                leaves.append((q, charge, chain_ceiling(q)))
            q_plus_one *= 2
    return leaves


def upper_bounds(limit, max_leaves):
    leaves = remaining_terminal_leaves(limit)
    unknown = universal_ceiling(limit + 1)
    # Give any unseen leaves the same conservative bound and zero 3-adic cost.
    # Using dummy leaves also covers forests with fewer than the specified count.
    table = {(0, 0): Fraction(1)}
    for q, charge, ceiling in leaves:
        for (count, cost), value in tuple(table.items()):
            if count < max_leaves and cost + charge <= THREE_BUDGET:
                key = (count + 1, cost + charge)
                table[key] = max(table.get(key, Fraction(0)), value * ceiling)
    return leaves, [
        max(value * unknown ** (count - seen)
            for (seen, _), value in table.items() if seen <= count)
        for count in range(max_leaves + 1)
    ]


def viable_triples(leaves, limit):
    unseen = (None, 0, universal_ceiling(limit + 1))
    return {
        tuple(sorted(q for q, _, _ in triple if q is not None))
        for triple in combinations([*leaves, unseen, unseen, unseen], 3)
        if sum(cost for _, cost, _ in triple) <= THREE_BUDGET
        and prod(bound for _, _, bound in triple) >= MINIMUM_ABUNDANCE
    }


def smallest_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if factors[multiple] == multiple:
                    factors[multiple] = p
    return factors


def forest_ceiling(limit, terminal_primes, forbidden):
    """Bound a cut of the forest when the prescribed terminals are all seen."""
    eligible = eligible_primes(limit)
    eligible[forbidden] = 0
    factors = smallest_factors(limit + 1)
    terminal_masks = {q: 1 << i for i, q in enumerate(terminal_primes)}
    trees = {}

    for q in range(5, limit + 1, 2):
        if not eligible[q]:
            continue
        remaining = q + 1
        mask, cost, value = 0, 0, Fraction(q + 1, q)
        while remaining > 1:
            p = factors[remaining]
            remaining //= p
            if p == 2:
                continue
            if p == 3:
                cost += 1
                continue
            if p not in trees:
                break
            child_mask, child_cost, child_value = trees[p]
            if mask & child_mask:
                # Two different child trees sharing a terminal cannot coexist.
                break
            mask |= child_mask
            cost += child_cost
            value *= child_value
        else:
            mask = mask or terminal_masks.get(q, 0)
            if mask and cost <= THREE_BUDGET:
                trees[q] = (mask, cost, value)

    table = {(0, 0): Fraction(1)}
    for mask, cost, value in trees.values():
        for (used, spent), weight in tuple(table.items()):
            if not (mask & used) and spent + cost <= THREE_BUDGET:
                key = (mask | used, spent + cost)
                table[key] = max(table.get(key, Fraction(0)), value * weight)
    all_seen = (1 << len(terminal_primes)) - 1
    prefix_ceiling = max(
        (value for (used, _), value in table.items() if used == all_seen),
        default=Fraction(0),
    )
    # Beyond the cutoff, assign every vertex to a descendant terminal.
    return prefix_ceiling * universal_ceiling(limit + 1) ** len(terminal_primes)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--limit", type=int, default=50_000)
    cli.add_argument("--leaves", type=int, default=6)
    args = cli.parse_args()
    if args.limit < 31 or args.leaves < 1:
        cli.error("cutoff must be at least 31 and leaves must be positive")
    leaf_data, bounds = upper_bounds(args.limit, args.leaves)
    print(f"{len(leaf_data)} terminal primes through {args.limit}")
    print(f"Minimum required abundance {float(MINIMUM_ABUNDANCE):.12f}")
    for i, bound in enumerate(bounds[1:], 1):
        print(f"{i:2} leaves: ceiling {float(bound):.12f}; below minimum: {bound < MINIMUM_ABUNDANCE}")
    for q, charge, ceiling in sorted(leaf_data)[:10]:
        print(f"{q:4} requires {charge} threes, chain ceiling {float(ceiling):.12f}")

    if args.leaves >= 3:
        triples = viable_triples(leaf_data, args.limit)
        print(f"Terminal triples still possible: {sorted(triples)}")
        if triples == {(5, 23, 31)} and args.limit >= 37:
            for q in (19, 37):
                ceiling = forest_ceiling(args.limit, (5, 23, 31), q)
                print(f"Without {q}: ceiling {float(ceiling):.12f}; "
                      f"below minimum: {ceiling < MINIMUM_ABUNDANCE}")
