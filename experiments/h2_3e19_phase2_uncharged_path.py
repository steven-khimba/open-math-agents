"""Exclude a single high spine in the 3^19 phase-two branch.

The fixed phase-two closure leaves twelve copies of 3 for the residual
forest.  This replay starts from every raw prefix through 4095 retained
by the general tail ceiling.  Above 4095 it permits one unary high path.

Every high row may absorb any subset of the still-free small endpoints.
These are side attachments to the high spine, and they may occur at any
height.  The first high row may also be Mersenne, leaving all endpoints
for later attachment.  By default a row may spend any number of the
remaining copies of 3.  The --uncharged flag reproduces the smaller
baseline in which the prefix has spent all twelve copies and no high row
is charged.

The scope excludes a high fork and two separate high ancestry paths.
Every free small endpoint must eventually attach to the spine because a
phase-two seed root is 1 modulo 16*ell and hence exceeds 4095 when
ell >= 353.  A row cannot contain another fixed simple prime or a second
copy of a simple child without creating a supply collision.
"""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache

from sympy import isprime

from h2_3e19_charge_replay import prefix_states
from h2_3e19_forced_terminal import FIXED_SIMPLE
from h2_3e19_phase2_small_children import (
    CUTOFF,
    MIN_INDEX,
    PHASE_TWO_ABUNDANCE,
)


@lru_cache(maxsize=None)
def prime(candidate):
    """Cache exact primality tests for repeated candidates below 2^64."""
    assert candidate < 2**64
    return isprime(candidate)


def replay(uncharged):
    upper = PHASE_TWO_ABUNDANCE
    lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    all_prefixes = list(
        prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True)
    )
    prefixes = ([state for state in all_prefixes if state[1] == 0]
                if uncharged else all_prefixes)

    visits = 0
    crossings = []
    connected = 0
    maximum_depth = 0
    maximum_candidate = 0

    def extend(endpoints, remaining_charge, current, abundance, depth):
        nonlocal visits, connected, maximum_depth, maximum_candidate
        visits += 1
        maximum_depth = max(maximum_depth, depth)

        if not endpoints and remaining_charge == 0 and current is not None:
            connected += 1
        if abundance >= lower:
            crossings.append(
                (depth, len(endpoints), remaining_charge, current, abundance)
            )
            return

        # If p is the first future prime, its whole unary tail contributes
        # at most (p+1)/(p-1).  Side attachments only make its parents grow
        # faster, so every path capable of reaching lower has p <= horizon.
        horizon = (lower + abundance) // (lower - abundance)
        ordered = tuple(endpoints)
        path_child = current or 1

        for mask in range(1 << len(ordered)):
            odd_part = path_child
            remaining_endpoints = []
            for index, endpoint in enumerate(ordered):
                if mask & (1 << index):
                    odd_part *= endpoint
                else:
                    remaining_endpoints.append(endpoint)

            maximum_payment = 0 if uncharged else remaining_charge
            three_power = 1
            for payment in range(maximum_payment + 1):
                successor = 2 * odd_part * three_power
                while successor - 1 <= horizon:
                    candidate = successor - 1
                    if (candidate > CUTOFF and
                            candidate not in FIXED_SIMPLE and
                            (current is None or candidate > current) and
                            prime(candidate)):
                        maximum_candidate = max(maximum_candidate, candidate)
                        extended = abundance * Fraction(candidate + 1, candidate)
                        if extended < upper:
                            extend(
                                tuple(remaining_endpoints),
                                remaining_charge - payment,
                                candidate,
                                extended,
                                depth + 1,
                            )
                    successor *= 2
                three_power *= 3

    for endpoints, remaining_charge, abundance in prefixes:
        extend(tuple(sorted(endpoints)), remaining_charge, None, abundance, 0)

    label = "uncharged" if uncharged else "all-charge"
    print(f"Mode: {label}.")
    print(f"{len(all_prefixes)} raw phase-two prefixes.")
    print(f"{len(prefixes)} prefixes replayed.")
    print(f"{visits} unary states visited, maximum depth {maximum_depth}.")
    print(f"Largest candidate prime tested: {maximum_candidate}.")
    print(f"States consuming every endpoint and all 3-charge: {connected}.")
    print(f"States reaching the lower abundance target: {len(crossings)}.")
    if crossings:
        print("Crossings by (remaining endpoints, remaining charge):")
        groups = Counter((row[1], row[2]) for row in crossings)
        for key, count in sorted(groups.items()):
            print(f"  {key}: {count}")

    expected = ((5475, 6436, 4, 5255167)
                if uncharged else (11632, 14778, 4, 149812183))
    assert len(all_prefixes) == 11632
    assert (len(prefixes), visits, maximum_depth, maximum_candidate) == expected
    assert connected == 0
    assert not crossings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--uncharged",
        action="store_true",
        help="require the prefix to spend all 3-charge and keep the high spine pure",
    )
    args = parser.parse_args()
    replay(args.uncharged)


if __name__ == "__main__":
    main()
