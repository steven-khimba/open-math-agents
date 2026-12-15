"""Replay a cap on phase-two primes above the prefix cutoff."""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path

from sympy import isprime, nextprime

from h2_3e19_charge_replay import native_input, run_checkpointed, run_native_input
from h2_3e19_phase2_small_children import (
    CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, prefix_states,
)


def ordered_growth(floors):
    least = CUTOFF
    excess = Fraction(1)
    for floor in sorted(floors):
        least = int(nextprime(max(least, floor - 1)))
        excess *= Fraction(least + 1, least)
    return excess


def growth_bound(vertex_cap, all_tree_shapes=False):
    p = CUTOFF + 1
    if all_tree_shapes:
        return ordered_growth((p,) * vertex_cap)

    fork = (p, p, 2 * p * p - 1)
    chain = (p, 2 * p - 1, 4 * p - 3)
    return max(ordered_growth(left + right + (p,) * (vertex_cap - 6))
               for left, right in combinations_with_replacement((fork, chain), 2))


def bounds_from_deleted_roots(records):
    """Bound the index when all phase-two seed roots were removed."""
    for line in records.splitlines():
        slots, index, _, may_stop, charge, numerator, denominator, count, *endpoints = map(int, line.split())
        if slots != 0 or may_stop != 1:
            yield index, None
            continue
        assert 0 <= charge <= 12 and len(set(endpoints)) == count == len(endpoints)
        assert all(p > 2 and p % 2 for p in endpoints) and prod(endpoints) == denominator
        assert numerator > 0
        dyadic = (numerator & -numerator).bit_length() - 1
        assert numerator >> dyadic == 3**(12 - charge)
        # A removed root pays one dyadic unit and consumes an endpoint
        # or a copy of 3. Every payment can be assigned only once.
        yield index, (dyadic + 23 + count + charge) // 4


def restored_root_indices(records):
    """Return indices surviving necessary exact root-restoration conditions.

    Every remaining phase-two seed root has a child above the prefix cutoff.
    After all roots are deleted, their direct-child sets therefore partition
    the recorded endpoints and unused copies of 3, with each root consuming
    a distinct high endpoint.
    """
    for line in records.splitlines():
        slots, index, _, may_stop, charge, numerator, denominator, count, *endpoints = map(int, line.split())
        if slots != 0 or may_stop != 1:
            yield index, None
            continue
        assert 0 <= charge <= 12 and len(set(endpoints)) == count == len(endpoints)
        assert all(p > 2 and p % 2 for p in endpoints) and prod(endpoints) == denominator
        dyadic = (numerator & -numerator).bit_length() - 1
        assert numerator >> dyadic == 3**(12 - charge)

        child_product = denominator * 3**charge
        high_children = sum(p > CUTOFF for p in endpoints)
        candidates = []
        for root_count in range(1, high_children + 1):
            exponent = dyadic + 23 + root_count
            if exponent % 4:
                continue
            ell = exponent // 4
            if (ell >= MIN_INDEX and isprime(ell) and child_product % 16 == 9
                    and (child_product - 1) % (8 * ell) == 0):
                candidates.append(ell)
        yield index, tuple(candidates)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--vertex-cap", type=int, required=True)
    parser.add_argument("--all-tree-shapes", action="store_true",
                        help="drop the assumption of two seed trees with three large primes each")
    parser.add_argument("--late-vertices", nargs=2, type=int, metavar=("FLOOR", "COUNT"),
                        help="assume at least COUNT vertices at or above FLOOR")
    parser.add_argument("--root-loss-power", type=int,
                        help="allow a total root-deletion loss up to 1 + 2^-POWER")
    parser.add_argument("--supply-through-power", type=int, choices=(38, 50, 64), default=64,
                        help="retain inherited supply obligations only through 2^POWER")
    parser.add_argument("--horizon-power", type=int, default=72)
    parser.add_argument("--refine-power", type=int, default=192)
    parser.add_argument("--checkpoint-dir", type=Path)
    parser.add_argument("--chunk-size", type=int, default=200)
    parser.add_argument("--native-jobs", type=int, default=1)
    parser.add_argument("--prefix-range", nargs=2, type=int, metavar=("START", "STOP"))
    parser.add_argument("--record-vertices", type=Path)
    parser.add_argument("--reuse-wider-power", type=int)
    parser.add_argument("--reuse-wider-dir", type=Path)
    args = parser.parse_args()
    minimum_cap = 1 if args.all_tree_shapes else 6
    if args.vertex_cap < minimum_cap or not 13 <= args.horizon_power <= args.refine_power:
        parser.error(f"require vertex cap at least {minimum_cap} and 13 <= horizon power <= refine power")
    if args.root_loss_power is not None and args.root_loss_power < 1:
        parser.error("require a positive root-loss power")
    if args.chunk_size < 1 or args.native_jobs < 1 or (args.native_jobs > 1 and not args.checkpoint_dir):
        parser.error("require positive chunk size and jobs, and a checkpoint directory for multiple jobs")
    if args.reuse_wider_dir or args.reuse_wider_power is not None:
        if not (args.reuse_wider_dir and args.reuse_wider_power is not None
                and args.root_loss_power is not None and 1 <= args.reuse_wider_power <= args.root_loss_power):
            parser.error("supply the wider checkpoint directory and a positive loss power no larger than the target power")
        if args.reuse_wider_dir == args.checkpoint_dir:
            parser.error("use a distinct checkpoint directory for the narrower replay")

    upper = PHASE_TWO_ABUNDANCE
    base_lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    lower = base_lower
    if args.root_loss_power is not None:
        lower /= 1 + Fraction(1, 1 << args.root_loss_power)
    states = list(prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True))
    bound = growth_bound(args.vertex_cap, args.all_tree_shapes)
    if args.late_vertices:
        floor, required = args.late_vertices
        if not (CUTOFF < floor and 1 <= required <= args.vertex_cap):
            parser.error("require FLOOR above the prefix cutoff and COUNT in 1..vertex-cap")
        late_bound = ordered_growth((CUTOFF + 1,) * (args.vertex_cap - required)
                                    + (floor,) * required)
        bound = min(bound, late_bound)
    chosen = [state for state in states if state[2] * bound >= lower]
    print(f"{len(chosen)}/{len(states)} eligible prefixes at cap {args.vertex_cap}.", flush=True)
    bounds = [(1 << power, minimum - 2)
              for power, minimum in ((38, 8), (50, 9), (64, 10))
              if power <= args.supply_through_power]
    options = ["--vertex-cap", str(args.vertex_cap)]
    if args.late_vertices:
        options.extend(["--late-vertices", str(floor), str(required)])
    search_options = tuple(options)
    if args.record_vertices:
        if args.checkpoint_dir or args.late_vertices:
            parser.error("vertex recording requires a single slice without late vertices")
        options.extend(["--record-vertices", str(args.record_vertices.resolve())])
    horizon = (1 << args.horizon_power) - 1
    refine_horizon = (1 << args.refine_power) - 1
    if args.reuse_wider_dir:
        from h2_3e19_phase2_unrestricted import proved_prefixes

        wider_lower = base_lower / (1 + Fraction(1, 1 << args.reuse_wider_power))
        wider = [state for state in prefix_states(CUTOFF, 12, wider_lower, upper, terminal_is_seed=True)
                 if state[2] * bound >= wider_lower]
        wider_parameters = (horizon, refine_horizon, wider_lower, 0, True, 12, bounds, upper)
        digest = sha256(args.native.read_bytes()).digest()
        closed = set(proved_prefixes(wider, args.reuse_wider_dir, wider_parameters,
                                     digest, args.chunk_size, search_options))
        remaining = [state for state in chosen if state not in closed]
        print(f"{len(chosen) - len(remaining)} prefixes closed in the wider interval.", flush=True)
        chosen = remaining
    start, stop = args.prefix_range or (0, len(chosen))
    if not 0 <= start <= stop <= len(chosen):
        parser.error("prefix range is outside the filtered list")
    if args.checkpoint_dir:
        parameters = (horizon, refine_horizon, lower, 0, True, 12, bounds, upper)
        visits, unresolved, refined = run_checkpointed(
            args.native, chosen, start, stop, parameters, args.checkpoint_dir,
            args.chunk_size, args.native_jobs, options,
        )
    else:
        request = native_input(chosen[start:stop], horizon, refine_horizon, lower, 100, True, 12, bounds, upper)
        visits, unresolved, refined = run_native_input(args.native, request, options)
    print(f"{visits} visits, {unresolved} unresolved, {refined} refined.", flush=True)
    if args.record_vertices:
        records = args.record_vertices.read_text()
        root_bounds = list(bounds_from_deleted_roots(records))
        restored = restored_root_indices(records)
        assert len(root_bounds) == unresolved
        if args.root_loss_power is not None:
            for (index, maximum), (record_index, candidates) in zip(root_bounds, restored, strict=True):
                assert record_index == index
                status = f"index at most {maximum}" if maximum is not None else "unresolved"
                exact = ("unreadable" if candidates is None else
                         "none" if not candidates else ", ".join(map(str, candidates)))
                print(f"Prefix {start + index} after deleting all seed roots: {status}; "
                      f"restorable prime indices {exact}.", flush=True)


if __name__ == "__main__":
    main()
