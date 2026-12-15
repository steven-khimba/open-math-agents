"""Verify the joint tail restriction on the phase-two prefix list."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache

from h2_3e19_charge_replay import prefix_states
from sympy import isprime

from h2_3e19_marked_supports import (
    SCALE, independent_excess, joint_excess, least_start, mersenne_excess, reaches, roundup,
)
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE
from h2_3e19_support_replay import small_rows


@cache
def path_growth(prime, depth):
    basic = Fraction(prime + 1, prime - 1)
    if depth == 0:
        return basic
    multiplier = 2
    while multiplier <= 12 and not isprime(multiplier * prime - 1):
        multiplier += 2
    first = multiplier * prime - 1
    later = Fraction((multiplier + 2) * prime, (multiplier + 2) * prime - 2)
    return min(basic, Fraction(prime + 1, prime) * max(path_growth(first, depth - 1), later))


@cache
def screened_mersenne_excess(cutoff):
    exponent = (cutoff + 1).bit_length() | 1
    if exponent > 127:
        return mersenne_excess(cutoff)
    tail = Fraction(8, 3 * ((1 << 129) - 2))
    for index in range(exponent, 128, 2):
        prime = (1 << index) - 1
        if isprime(prime):
            tail += path_growth(prime, 3) - 1
    return min(mersenne_excess(cutoff), roundup(tail.numerator * SCALE, tail.denominator))


@cache
def screened_start_excess(cutoff, odd_part):
    prime = least_start(cutoff, odd_part)
    # A different start for this odd part is at least 2*p+1.
    # Its entire path is bounded by the first factor 1+1/p.
    excess = path_growth(prime, 3) - 1
    return roundup(excess.numerator * SCALE, excess.denominator)


def passes_joint_tail(state, cutoff, target, screen_mersenne=False, screen_other=False):
    endpoints, charge, abundance = state
    ordered = tuple(sorted(endpoints))
    if not reaches(abundance, independent_excess(cutoff, ordered, charge), target):
        return False
    if screen_other:
        excess = joint_excess(cutoff, ordered, charge, screened_start_excess)
    else:
        excess = joint_excess(cutoff, ordered, charge)
    if screen_mersenne:
        excess += screened_mersenne_excess(cutoff) - mersenne_excess(cutoff)
    return reaches(abundance, excess, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screen-mersenne", action="store_true")
    parser.add_argument("--screen-other-starts", action="store_true")
    args = parser.parse_args()
    upper = PHASE_TWO_ABUNDANCE
    lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    states = list(prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True))
    rows = {p: children for p, children, _, _ in small_rows(CUTOFF)}

    @cache
    def closure(p):
        return frozenset({p}).union(*(closure(q) for q in rows[p]))

    groups = Counter()
    common = supplied = None
    for state in states:
        if not passes_joint_tail(state, CUTOFF, lower, args.screen_mersenne, args.screen_other_starts):
            continue
        endpoints, _, _ = state
        support = frozenset().union(*(closure(p) for p in endpoints))
        groups[tuple(sorted(p for p in support if p <= 127))] += 1
        used = support - endpoints
        common = support if common is None else common & support
        supplied = used if supplied is None else supplied & used

    print(f"{sum(groups.values())} of {len(states)} phase-two prefixes remain.")
    print(f"Compulsory primes: {sorted(common or ())}.")
    print(f"Compulsory primes with a supplier already selected: {sorted(supplied or ())}.")
    for support, count in sorted(groups.items()):
        print(support, count)


if __name__ == "__main__":
    main()
