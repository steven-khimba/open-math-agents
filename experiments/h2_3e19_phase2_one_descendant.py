"""Screen phase-two seed roots with one large descendant of bounded dyadic cost."""

import argparse
from fractions import Fraction
from functools import lru_cache
import json
from math import gcd, prod
from pathlib import Path

from sympy import isprime

from h2_3e19_charge_replay import prefix_states
from h2_3e19_forced_terminal import FIXED_SIMPLE
from h2_3e19_phase2_small_children import (
    CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, candidate_indices, subtree,
    replay_reserved_tree, verify_subtree_gaps,
)


THREES = tuple(3**j for j in range(13))
WHEEL = prod((3, 5, 7, 11, 13, 17, 19, 23, 29, 31))
NATIVE_CASES = {(189671, 15173681), (10526941, 168431057)}


@lru_cache(maxsize=131072)
def possible_children(odd_part, max_cost):
    return tuple((odd_part << cost) - 1 for cost in range(1, max_cost + 1)
                 if (odd_part << cost) - 1 > CUTOFF
                 and isprime((odd_part << cost) - 1))


def roots_from_prefix(endpoints, budget, max_cost):
    products = [1]
    for prime in sorted(endpoints):
        products += [value * prime for value in products]
    for child_mask, child_product in enumerate(products):
        unused = (len(products) - 1) ^ child_mask
        for child_charge in range(budget + 1):
            for child in possible_children(child_product * THREES[child_charge], max_cost):
                if child in FIXED_SIMPLE:
                    continue
                wanted = child % 8  # Every odd residue is its own inverse modulo 8.
                root_mask = unused
                while True:
                    root_product = products[root_mask]
                    for root_charge in range(budget - child_charge + 1):
                        odd_part = root_product * THREES[root_charge]
                        if odd_part % 8 == wanted:
                            root = 2 * odd_part * child - 1
                            if root not in FIXED_SIMPLE and gcd(root, WHEEL) == 1:
                                yield root, child
                    if not root_mask:
                        break
                    root_mask = (root_mask - 1) & unused


def high_cost_allocations(endpoints, budget):
    products = [1]
    for prime in sorted(endpoints):
        products += [value * prime for value in products]
    for root_mask, root_product in enumerate(products):
        for root_charge in range(budget + 1):
            root_odd = root_product * THREES[root_charge]
            if root_odd % 8 != 7:
                continue
            unused = (len(products) - 1) ^ root_mask
            child_mask = unused
            while True:
                child_product = products[child_mask]
                for child_charge in range(budget - root_charge + 1):
                    yield root_odd, child_product * THREES[child_charge]
                if not child_mask:
                    break
                child_mask = (child_mask - 1) & unused


def fixed_index_candidates(index, prefixes):
    powers = {}
    value = 1
    while value not in powers:
        powers[value] = len(powers)
        value = 2 * value % index
    period = len(powers)
    inverse = {x: pow(x, -1, index) for x in range(1, index)}
    seed = ((1 << (4 * index)) + 1) // 17
    max_cost = 4 * index - 24
    survivors = set()
    tried = 0
    for endpoints, budget, _ in prefixes:
        for root_odd, child_odd in high_cost_allocations(endpoints, budget):
            product = root_odd * child_odd
            coefficient = product % index
            rhs = (root_odd + 1) % index
            if coefficient == 0:
                if rhs:
                    continue
                costs = range(3, max_cost + 1)
            else:
                residue = powers.get(rhs * inverse[coefficient] % index)
                if residue is None:
                    continue
                costs = range(3 + (residue - 3) % period, max_cost + 1, period)
            for cost in costs:
                child = (child_odd << cost) - 1
                if child <= CUTOFF:
                    continue
                root = (product << (cost + 1)) - 2 * root_odd - 1
                tried += 1
                if seed % root == 0 and isprime(root) and isprime(child):
                    survivors.add((root, child, cost))
    print(f"Index {index}: {tried} allocations and costs tested, "
          f"{len(survivors)} surviving root-and-child pairs.", flush=True)
    return sorted(survivors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-cost", type=int, default=2)
    parser.add_argument("--verify-subtrees", action="store_true")
    parser.add_argument("--index", type=int, nargs="+", help="test all costs from three at fixed indices")
    parser.add_argument("--native", type=Path, help="native backend for a reserved-tree case")
    parser.add_argument("--case", type=int, nargs=2, metavar=("INDEX", "ROOT"))
    parser.add_argument("--checkpoint-dir", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.max_cost < 1:
        parser.error("maximum dyadic cost must be positive")
    if args.index and any(index < MIN_INDEX or not isprime(index) for index in args.index):
        parser.error("fixed indices must be surviving-range odd primes")
    if args.native or args.case or args.checkpoint_dir:
        if not (args.native and args.case and args.checkpoint_dir):
            parser.error("a native reserved-tree replay needs --native, --case and --checkpoint-dir")
        index, root = args.case
        if (index < MIN_INDEX or not isprime(index) or not isprime(root)
                or root % (16 * index) != 1 or pow(2, 4 * index, root) != root - 1):
            parser.error("require a seed root at a surviving-range prime index")
        replay_reserved_tree(args.native, args.checkpoint_dir, index, root)
        return
    target = PHASE_TWO_ABUNDANCE / (1 + Fraction(1, 2**(4 * MIN_INDEX)))
    prefixes = list(prefix_states(CUTOFF, 12, target, PHASE_TWO_ABUNDANCE, terminal_is_seed=True))
    if args.index:
        results = {index: fixed_index_candidates(index, prefixes) for index in args.index}
        if args.output is not None:
            args.output.write_text(json.dumps(results, indent=2) + "\n")
        return
    pairs = set()
    for endpoints, budget, _ in prefixes:
        pairs.update(roots_from_prefix(endpoints, budget, args.max_cost))
    print(f"{len(prefixes)} prefixes and {len(pairs)} root-and-child pairs.", flush=True)

    survivors = []
    unproved = []
    for root, child in sorted(pairs):
        if not isprime(root):
            continue
        indices = candidate_indices(root)
        if indices is None:
            unproved.append((root, child))
        else:
            survivors.extend((index, root, child) for index in indices)
    print(f"{len(survivors)} surviving index-and-root-and-child rows.")
    print(f"{len(unproved)} pairs with an uncertified index factorisation.")
    if args.verify_subtrees:
        assert not unproved
        for _, root, child in survivors:
            assert {p for p in subtree(root)[0] if p > CUTOFF} == {root, child}
        profiles = [(index, root) for index, root, _ in survivors]
        verify_subtree_gaps([profile for profile in profiles if profile not in NATIVE_CASES])
        if pending := sorted(set(profiles) & NATIVE_CASES):
            print(f"Separate native replays: {pending}")
    if args.output is not None:
        args.output.write_text(json.dumps({
            "candidates": survivors, "uncertified": unproved,
        }, indent=2) + "\n")


if __name__ == "__main__":
    main()
