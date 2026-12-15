"""Screen phase-two seed roots supplied entirely by children through 4095."""

import argparse
from fractions import Fraction
import json
from math import prod
from pathlib import Path
from runpy import run_path

from sympy import factorint, isprime

from h2_3e19_charge_replay import MAX_ABUNDANCE, prefix_states, run_checkpointed
from h2_3e19_forced_terminal import FIXED_SIMPLE
from h2_3e19_support_replay import small_odd_products, v2
from h2_fixed_repeated_scan import FactorisationIncomplete, factors


MIN_INDEX = 353
CUTOFF = 4095
PHASE_TWO_ABUNDANCE = MAX_ABUNDANCE * Fraction(17, 18)
REMAINING_CASE = (421, 6737)


def candidate_indices(root):
    """Return possible prime indices, or None if a factor lacks a proof."""
    odd = (root - 1) >> v2(root - 1)
    decomposition = {int(p): int(e) for p, e in factorint(odd).items()}
    assert prod(p**e for p, e in decomposition.items()) == odd
    try:
        if any(not isprime(p) if p < 2**64 else factors(p, 30) != {p: 1}
               for p in decomposition):
            return None
    except FactorisationIncomplete:
        return None
    return [index for index in decomposition
            if index >= MIN_INDEX and pow(2, 4 * index, root) == root - 1]


def certify_seed_root(index, root):
    # A numerical root candidate can exclude the entire index only after
    # its primality and divisibility in the binary seed are certified.
    assert root > 17 and root % (16 * index) == 1
    assert isprime(root) if root < 2**64 else factors(root, 30) == {root: 1}
    assert pow(2, 4 * index, root) == root - 1


def subtree(root):
    seen = {root}
    pending = [root]
    charge = 0
    while pending:
        node = pending.pop()
        parts = {int(p): int(e) for p, e in factorint(node + 1).items()}
        assert prod(p**e for p, e in parts.items()) == node + 1
        assert all(isprime(p) if p < 2**64 else factors(p, 30) == {p: 1} for p in parts)
        for prime, multiplicity in parts.items():
            if prime == 3:
                charge += multiplicity
            elif prime != 2:
                assert prime not in FIXED_SIMPLE and prime != 17
                assert multiplicity == 1 and prime not in seen
                seen.add(prime)
                pending.append(prime)
    return seen, charge, prod(Fraction(p + 1, p) for p in seen)


def verify_subtree_gaps(candidates):
    notes = Path(__file__).resolve().parents[1] / "research/erdos1052"
    pure = run_path(str(notes / "erdos1052-pure-forest-gap.py"))
    verify_gap = run_path(str(notes / "erdos1052-semiprime-three-intervals.py"))["verify_gap"]
    closed = 0
    for candidate in candidates:
        if candidate == REMAINING_CASE:
            continue
        index, root = candidate
        certify_seed_root(index, root)
        reserved, charge, abundance = subtree(root)
        omitted = FIXED_SIMPLE | {17} | reserved

        def pure_vertices(roots, cutoff, horizon):
            return (row for row in pure["next_vertices"](roots, cutoff, horizon)
                    if row[0] not in omitted)

        def could_be_prime(prime):
            return prime not in omitted and pure["could_be_prime"](prime)

        center = PHASE_TWO_ABUNDANCE / abundance
        if center > 1:
            verify_gap(center * (1 - Fraction(1, 2**96)), center,
                       pure_vertices, could_be_prime, budget=12 - charge)
        closed += 1
    print(f"Closed {closed} candidates by removing their forced subtrees.")


def replay_reserved_tree(executable, checkpoint_dir, index, root):
    certify_seed_root(index, root)
    reserved, charge, abundance = subtree(root)
    # A reserved vertex above the cutoff cannot reappear if it
    # would have to supply a smaller reserved vertex. A smallest
    # reappearing vertex would violate this property.
    assert all(any(p < q and (q + 1) % p == 0 for p in reserved)
               for q in reserved if q > CUTOFF)
    upper = PHASE_TWO_ABUNDANCE / abundance
    minimum_a = min(4 * index, 1684)
    target = upper / (1 + Fraction(1, 2**minimum_a))
    cap = 12 - charge
    states = list(prefix_states(CUTOFF, cap, target, upper, terminal_is_seed=True,
                                omitted=reserved))
    print(f"Index {index}, seed root {root}: {len(states)} residual prefixes.", flush=True)
    reserved_charge = 2 + charge
    known = [(1 << exponent, minimum - reserved_charge)
             for exponent, minimum in ((38, 8), (50, 9), (64, 10), (96, 11))
             if minimum > reserved_charge]
    parameters = ((1 << 68) - 1, (1 << 180) - 1, target, 0, True, cap, known, upper)
    counts = run_checkpointed(
        executable, states, 0, len(states), parameters, checkpoint_dir, 100, 1,
    )
    print(f"Index {index}: {counts[0]} visits, {counts[1]} unresolved, "
          f"{counts[2]} refined.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the finite index and root candidates")
    parser.add_argument("--verify-subtrees", action="store_true",
                        help="check the abundance gaps after reserving the seed subtrees")
    parser.add_argument("--native-421", type=Path, help="replay the remaining index 421 case")
    parser.add_argument("--checkpoint-dir", type=Path, help="checkpoint directory for index 421")
    args = parser.parse_args()
    if args.native_421:
        if args.checkpoint_dir is None:
            parser.error("--native-421 requires --checkpoint-dir")
        replay_reserved_tree(args.native_421, args.checkpoint_dir, *REMAINING_CASE)
        return
    upper = PHASE_TWO_ABUNDANCE
    target = upper / (1 + Fraction(1, 2**(4 * MIN_INDEX)))
    prefixes = list(prefix_states(CUTOFF, 12, target, upper, terminal_is_seed=True))
    minimum_root = 16 * MIN_INDEX + 1
    candidates = set()
    maximum_product = 0
    for endpoints, charge, _ in prefixes:
        maximum_product = max(maximum_product, 3**charge * prod(endpoints))
        for odd_part in small_odd_products(endpoints, charge):
            root = 2 * odd_part - 1
            if root >= minimum_root and root % 16 == 1 and root not in FIXED_SIMPLE:
                candidates.add(root)
    print(f"{len(prefixes)} prefixes and {len(candidates)} distinct root candidates.", flush=True)
    print(f"Maximum small resource product: {maximum_product}.", flush=True)

    survivors = []
    unproved = []
    for root in sorted(candidates):
        if not isprime(root):
            continue
        indices = candidate_indices(root)
        if indices is None:
            unproved.append(root)
            continue
        survivors.extend((index, root) for index in indices)
    survivors.sort()
    print(f"{len(survivors)} candidates at surviving prime indices.")
    if survivors:
        print(f"First and last (index, root): {survivors[0]}, {survivors[-1]}.")
    print(f"Candidates with an uncertified index factorisation: {unproved}")
    if args.output is not None:
        args.output.write_text(json.dumps({
            "candidates": survivors, "uncertified": unproved,
            "maximum_product": maximum_product,
        }, indent=2) + "\n")


    if args.verify_subtrees:
        assert not unproved and REMAINING_CASE in survivors
        verify_subtree_gaps(survivors)


if __name__ == "__main__":
    main()
