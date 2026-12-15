"""Bound the number of leaves of the subforest induced by the primes above 4095."""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

from h2_3e19_charge_replay import bound_parts, could_be_prime, next_rows, prefix_states, run_checkpointed
from h2_3e19_phase2_joint_prefixes import passes_joint_tail
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE


def replay(leaf_cap, free_mersenne=False, raw=False):
    upper = PHASE_TWO_ABUNDANCE
    lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    counts = Counter()

    def extend(endpoints, charge, abundance, last, unused_leaves):
        counts["visits"] += 1
        if abundance >= lower:
            counts["in interval"] += 1
            return
        high = {q for q in endpoints if q > CUTOFF}
        # All future Mersenne starts together cost at most 4/(p+1)
        # in reciprocal deficit by summing the geometric series.
        paths = len(high) + unused_leaves + (2 if free_mersenne else 0)
        # The future rows can be partitioned into at most this many paths.
        # Each path starting at >= p has growth <= (p+1)/(p-1).
        # Bernoulli gives abundance/lower >= 1 - 2*paths/(p+1).
        ceiling = int(2 * paths * lower / (lower - abundance)) - 1
        for p, children, spent, _ in next_rows(endpoints, charge, last, ceiling):
            free_leaf = free_mersenne and not children and not spent
            new_leaf = not free_leaf and not high.intersection(children)
            if new_leaf and not unused_leaves:
                continue
            updated = abundance * Fraction(p + 1, p)
            if updated < upper and could_be_prime(p):
                extend((endpoints - children) | {p}, charge - spent, updated, p,
                       unused_leaves - new_leaf)

    for state in prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True):
        if raw or passes_joint_tail(state, CUTOFF, lower, True, True):
            counts["prefixes"] += 1
            extend(*state, CUTOFF, leaf_cap)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--leaf-cap", type=int, required=True)
    parser.add_argument("--free-mersenne", action="store_true",
                        help="leave the number of Mersenne leaves unrestricted")
    parser.add_argument("--through-power", type=int,
                        help="count leaves through 2^POWER, bounding all later growth")
    parser.add_argument("--native", type=Path)
    parser.add_argument("--raw", action="store_true",
                        help="use every raw prefix in the Python cross-check")
    parser.add_argument("--reuse-through-power", type=int)
    parser.add_argument("--checkpoint-dir", type=Path)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    if args.reuse_through_power is not None and not (
        args.through_power and 13 <= args.reuse_through_power < args.through_power
    ):
        parser.error("reuse requires an earlier cutoff of at least 2^13")
    if args.free_mersenne and args.through_power is not None:
        parser.error("the finite cutoff requires a cap on all leaves")
    if args.leaf_cap < 1:
        parser.error("require a positive leaf cap")
    if args.through_power is not None and (not args.native or args.through_power < 13):
        parser.error("a finite cutoff requires native mode and a power of at least 13")
    if args.native:
        if not args.checkpoint_dir or args.jobs < 1:
            parser.error("native replay needs a checkpoint directory and positive job count")
        upper = PHASE_TWO_ABUNDANCE
        lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
        if args.through_power:
            # At the cutoff each free high endpoint has a different high
            # leaf below it. The small endpoints and unused charge are
            # bounded by the initial prefix, even after high attachments.
            initial = prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True)
            resources = max(len(ep) + charge for ep, charge, _ in initial)
            original_lower = lower
            tail = Fraction(*bound_parts(1 << args.through_power, resources + args.leaf_cap))
            lower /= tail
            print(f"Through 2^{args.through_power}, initial resource bound {resources}.", flush=True)
        states = list(prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True))
        # The leaf bound supplies the entire horizon at each step.
        parameters = (CUTOFF, CUTOFF, lower, 0, True, 12, [], upper)
        option = "--non-mersenne-leaves" if args.free_mersenne else "--high-leaves"
        if args.reuse_through_power:
            from h2_3e19_phase2_unrestricted import proved_prefixes

            earlier_tail = Fraction(*bound_parts(1 << args.reuse_through_power, resources + args.leaf_cap))
            earlier_lower = original_lower / earlier_tail
            earlier = list(prefix_states(CUTOFF, 12, earlier_lower, upper, terminal_is_seed=True))
            previous = (CUTOFF, CUTOFF, earlier_lower, 0, True, 12, [], upper)
            closed = set(proved_prefixes(earlier, args.checkpoint_dir, previous,
                                         sha256(args.native.read_bytes()).digest(), 250,
                                         (option, str(args.leaf_cap))))
            states = [state for state in states if state not in closed]
            print(f"{len(states)} prefixes to replay after checkpoint reuse.", flush=True)
        visits, unresolved, _ = run_checkpointed(
            args.native, states, 0, len(states), parameters, args.checkpoint_dir,
            250, args.jobs, (option, str(args.leaf_cap)),
        )
        stats = {"prefixes": len(states), "visits": visits, "in interval": unresolved}
    else:
        stats = replay(args.leaf_cap, args.free_mersenne, args.raw)
    label = "Non-Mersenne high leaves" if args.free_mersenne else "High leaves"
    print(f"{label} <= {args.leaf_cap}: {stats['prefixes']} prefixes, "
          f"{stats['visits']} visits, {stats['in interval']} unresolved.")
