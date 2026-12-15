"""Verify the finite reciprocal bound and the saturated root-deletion records."""

import argparse
from fractions import Fraction
from math import gcd
from pathlib import Path

from h2_3e19_charge_replay import bound_parts
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, prefix_states
from h2_3e19_phase2_vertex_cap import bounds_from_deleted_roots, restored_root_indices


def worst_weight():
    # A prime q = 1 + 16*ell*i above 4095 must be coprime to 105.
    # The first twelve admissible multipliers maximise the weight.
    weights = []
    for residue in range(105):
        if gcd(residue, 105) != 1:
            continue
        indices = [i for i in range(1, 106) if gcd(1 + 16 * residue * i, 105) == 1]
        assert len(indices) >= 12
        weights.append(sum(Fraction(1, i) for i in indices[:12]))
    return max(weights)


def prefix_index_bound(state, slots, cost_limits=()):
    """Bound ell using only the prefix and a cap on high nonroots."""
    _, charge, abundance = state
    cost = (abundance.numerator & -abundance.numerator).bit_length() - 1
    assert abundance.numerator >> cost == 3**(12 - charge)
    # At most slots roots, each contributing at most 3. The j
    # already retained nonroots contribute at most (3/2)^j * 2^paid.
    base = 17 * abundance.denominator * 3**(charge + slots)
    paid = 0
    for j in range(slots):
        next_cost = (base * 3**j).bit_length() - j + paid
        if j < len(cost_limits):
            next_cost = min(next_cost, cost_limits[j])
        paid += next_cost
    return (cost + paid + 23 + slots) // 4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path)
    args = parser.parse_args()
    lower = PHASE_TWO_ABUNDANCE / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    states = list(prefix_states(CUTOFF, 12, lower, PHASE_TWO_ABUNDANCE, terminal_is_seed=True))
    assert len(states) == 11632
    resources = max(len(ep) + charge for ep, charge, _ in states)
    assert max(a for _, _, a in states) * Fraction(*bound_parts(1 << 26, resources)) < lower
    # Each high leaf is a nonroot. See the finite-cutoff leaf replays
    # for the second through fifth entries.
    # Truncate instead of deleting roots. At most twelve high vertices
    # leave at most 22 resources, within the loss-58 replay's budget.
    assert Fraction(*bound_parts(1 << 64, resources + 12)) < 1 + Fraction(1, 1 << 58)
    records = args.records.read_text()
    assert len(records.splitlines()) == 46
    for line in records.splitlines():
        slots, _, _, may_stop, _, _, _, count, *endpoints = map(int, line.split())
        assert may_stop and count == len(endpoints)
        eligible = sum(p > CUTOFF and p % 16 == 1 for p in endpoints)
        assert 12 - slots - eligible >= 11
    # Otherwise >=13 high vertices give >=7 nonroots by distinct children.
    # The truncated nonroot replay at 2^80 separately excludes <=8.
    limits = (26, 38, 52, 62, 64, 64, 64, 80, 80)
    for slots in (10, 11, 12, 13, 14, 15, 20):
        ceiling = max(prefix_index_bound(state, slots) for state in states)
        refined = max(prefix_index_bound(state, slots, limits) for state in states)
        print(f"At most {slots} high nonroots: index at most {ceiling}, "
              f"refined to {refined} by the location bounds.")
    weight = worst_weight()
    threshold = weight * (2**58 + 1) // 16 + 1
    assert 16 * threshold > 2**50
    assert weight / (16 * threshold) < Fraction(1, 2**58 + 1)
    bounds = list(bounds_from_deleted_roots(records))
    restored = list(restored_root_indices(records))
    assert len(bounds) == len(restored) == 46
    saturated = 0
    maxima = []
    for line, (_, maximum), (_, indices) in zip(records.splitlines(), bounds, restored, strict=True):
        if maximum is not None:
            assert indices == ()
            saturated += 1
        else:
            slots, _, _, may_stop, charge, numerator, denominator, *_ = map(int, line.split())
            assert slots > 0 and may_stop == 1 and 0 <= charge <= 12
            cost = (numerator & -numerator).bit_length() - 1
            assert numerator >> cost == 3**(12 - charge)
            # Sort remaining nonroot costs increasingly. At each step
            # replace all factors 2^h at least as large as the next one
            # by zero. The resulting integer 17*product - 1 is nonzero
            # and divisible by 2^next. Each row contributes at most
            # a factor 3 times its retained dyadic multiplier.
            scale = 17 * 3**(slots + 12 + charge) * denominator
            paid = 0
            for _ in range(slots):
                paid += ((scale << paid) + 1).bit_length() - 1
            maximum = (cost + paid + 23 + 12) // 4
        maxima.append(maximum)
    assert max(maxima) < threshold
    print(f"Weight {weight}, index threshold {threshold}, maximum index bound "
          f"{max(maxima)}, {saturated} saturated and {len(bounds)-saturated} one-slot records excluded.")


if __name__ == "__main__":
    main()
