"""Screen phase-two seed trees with a bare cost-one path above one bottom row."""

import argparse
from fractions import Fraction
from pathlib import Path
import subprocess

from sympy import isprime, primerange

from h2_3e19_phase2_small_children import (
    CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, prefix_states,
)
from h2_3e19_support_replay import small_odd_products


def bad_steps(modulus):
    """Earliest j with 1 + 2^j r divisible by modulus, or no such j."""
    first = [None] * modulus
    residue = modulus - 1
    step = 0
    while first[residue] is None:
        first[residue] = step
        residue = residue * ((modulus + 1) // 2) % modulus
        step += 1
    return first


def heights(index, maximum):
    by_odd_residue = [[] for _ in range(index)]
    residue = 1
    inverse_two = (index + 1) // 2
    for height in range(1, maximum):
        by_odd_residue[residue].append(height)
        residue = residue * inverse_two % index
    return by_odd_residue


def screen(index, odd_parts):
    budget = 4 * index - 23
    positions = heights(index, budget)
    seed = ((1 << (4 * index)) + 1) // 17
    sieves = [(p, bad_steps(p), [pow(2, h, p) for h in range(budget)])
              for p in primerange(3, 100)]
    tails = tested = 0
    survivors = []
    for odd_part in odd_parts:
        residues = [(p, table, powers, odd_part % p) for p, table, powers in sieves]
        for height in positions[odd_part % index]:
            limit = budget - height
            for p, table, powers, residue in residues:
                failure = table[(powers[height] * residue - 2) % p]
                if failure is not None:
                    limit = min(limit, failure - 1)
                    if limit < 1:
                        break
            if limit < 1:
                continue
            # A bare edge is q = 2*p - 1, so it doubles p-1.
            bottom = (odd_part << height) - 1
            if bottom <= CUTOFF:
                continue
            tails += 1
            for edges in range(1, limit + 1):
                root = ((bottom - 1) << edges) + 1
                if root % (16 * index) != 1:
                    continue
                tested += 1
                if seed % root == 0:
                    survivors.append((root, bottom, edges))
    print(f"Index {index}: {tails} wheel survivors, {tested} seed tests, "
          f"{len(survivors)} surviving trees.", flush=True)
    for row in survivors:
        print(row, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--single-jump-native", type=Path,
                        help="screen paths with one non-cost-one edge")
    parser.add_argument("indices", nargs="+", type=int)
    args = parser.parse_args()
    if any(index < MIN_INDEX or not isprime(index) for index in args.indices):
        parser.error("require prime phase-two indices at least 353")
    upper = PHASE_TWO_ABUNDANCE
    lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    states = prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True)
    odds = sorted({d for endpoints, charge, _ in states
                   for d in small_odd_products(endpoints, charge)})
    print(f"{len(odds)} possible bottom odd parts.", flush=True)
    for index in args.indices:
        if args.single_jump_native is None:
            screen(index, odds)
        else:
            request = f"{index} {len(odds)}\n" + "\n".join(map(str, odds)) + "\n"
            subprocess.run([str(args.single_jump_native.resolve())],
                           input=request, text=True, check=True)


if __name__ == "__main__":
    main()
