"""Bound the 3-supply of truncated binary forests by exact enumeration."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from sympy import isprime
from sympy.ntheory.primetest import mr

from h2_3e19_forced_terminal import FIXED_SIMPLE
from h2_3e19_support_replay import (
    CAPACITY,
    MAX_ABUNDANCE,
    small_rows,
)


@lru_cache(maxsize=16384)
def bound_parts(cutoff, resources):
    mersenne_denominator = (1 << (cutoff + 1).bit_length()) - 2
    return (
        (cutoff + 2)**resources * mersenne_denominator,
        cutoff**resources * (mersenne_denominator - 4),
    )


def can_reach(abundance, target, cutoff, resources):
    return can_reach_scaled(
        abundance.numerator * target.denominator,
        abundance.denominator * target.numerator, cutoff, resources,
    )


def can_reach_scaled(left, right, cutoff, resources):
    numerator, denominator = bound_parts(cutoff, resources)
    return left * numerator >= right * denominator


def prefix_states(cutoff, cap, target, upper=MAX_ABUNDANCE, *, terminal_is_seed=False,
                  omitted=frozenset()):
    if terminal_is_seed:
        omitted = omitted | {17}
    rows = [row for row in small_rows(cutoff)
            if row[0] not in omitted and not row[1] & omitted]

    def visit(index, endpoints, remaining, abundance):
        if index == len(rows):
            if can_reach(abundance, target, cutoff, len(endpoints) + remaining):
                yield endpoints, remaining, abundance
            return
        prime, children, cost, factor = rows[index]
        if cost <= remaining and children <= endpoints:
            extended = abundance * factor
            if extended < upper:
                yield from visit(
                    index + 1, (endpoints - children) | {prime},
                    remaining - cost, extended,
                )
        if prime != 17:
            yield from visit(index + 1, endpoints, remaining, abundance)

    yield from visit(0, frozenset(), cap, Fraction(1))


def next_rows(endpoints, remaining, after, horizon):
    if horizon <= after:
        return []
    largest_odd_part = (horizon + 1) // 2
    products = [(1, frozenset())]
    for prime in sorted(endpoints):
        products += [(value * prime, chosen | {prime}) for value, chosen in products
                     if value * prime <= largest_odd_part]
    candidates = []
    for charge in range(remaining + 1):
        for value, children in products:
            odd_part = 3**charge * value
            start = max(1, (after // odd_part).bit_length() - 1)
            successor = odd_part << start
            while successor <= horizon + 1:
                prime = successor - 1
                if prime > after and prime not in FIXED_SIMPLE:
                    candidates.append((prime, children, charge, value))
                successor *= 2
    return sorted(candidates)


def could_be_prime(candidate):
    if candidate < 2**64:
        return isprime(candidate)
    # A failed strong probable-prime test proves compositeness. Keep
    # candidates passing it, even when their primality is uncertified.
    return mr(candidate, [2, 3, 5, 7, 11, 13, 17])


def extend(endpoints, remaining, numerator, denominator, cutoff, horizon, target, counts):
    counts[0] += 1
    resources = len(endpoints) + remaining
    scaled_abundance = numerator * target.denominator
    scaled_target = denominator * target.numerator
    if can_reach_scaled(scaled_abundance, scaled_target, horizon, resources):
        counts[1] += 1
    latest = horizon
    deficit = scaled_target - scaled_abundance
    if deficit > 0:
        # The tail at H is at most 1/(1-(2*resources+4)/H) once
        # H > 2*resources+4. For a first prime p use H=p-1.
        latest = min(latest, 1 + (2 * resources + 4) * scaled_target // deficit)
    for prime, children, cost, child_product in next_rows(
        endpoints, remaining, cutoff, latest,
    ):
        if not can_reach_scaled(scaled_abundance, scaled_target, prime - 1, resources):
            break
        # The denominator is exactly the product of free endpoints.
        # Every factor in child_product cancels when prime is added.
        extended_num = numerator * ((prime + 1) // child_product)
        extended_den = (denominator // child_product) * prime
        if (extended_num * MAX_ABUNDANCE.denominator
                < extended_den * MAX_ABUNDANCE.numerator and could_be_prime(prime)):
            extend(
                (endpoints - children) | {prime}, remaining - cost,
                extended_num, extended_den, prime, horizon, target, counts,
            )


def native_input(states, horizon, refine_horizon, target, progress_every,
                 tight_tail, cap, supply_bounds, upper=MAX_ABUNDANCE):
    header = (horizon, refine_horizon, target.numerator, target.denominator,
              upper.numerator, upper.denominator,
              int(tight_tail), cap, len(supply_bounds), progress_every, len(states))
    lines = [" ".join(map(str, header))]
    lines.extend(f"{cutoff} {minimum}" for cutoff, minimum in supply_bounds)
    for endpoints, remaining, abundance in states:
        row = (remaining, abundance.numerator, abundance.denominator,
               len(endpoints), *sorted(endpoints))
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


def run_native_input(executable, request, native_options=()):
    result = subprocess.run(
        [str(executable.resolve()), *native_options], input=request,
        stdout=subprocess.PIPE, text=True, check=True,
    )
    visits, unresolved, refinements = map(int, result.stdout.split())
    return visits, unresolved, refinements


def run_native(executable, states, *parameters):
    return run_native_input(executable, native_input(states, *parameters))


def run_checkpointed(executable, states, start, stop, parameters, directory,
                     chunk_size, jobs, native_options=()):
    directory.mkdir(parents=True, exist_ok=True)
    binary_digest = sha256(executable.read_bytes()).digest()
    options_key = json.dumps(native_options).encode() if native_options else b""

    def run_chunk(lo, hi):
        request = native_input(states[lo:hi], *parameters)
        digest = sha256(binary_digest + options_key + request.encode()).hexdigest()
        checkpoint = directory / f"{lo}-{hi}-{digest}.json"
        try:
            counts = json.loads(checkpoint.read_text())
            if (isinstance(counts, list) and len(counts) == 3
                    and all(type(value) is int and value >= 0 for value in counts)
                    and counts[0] >= hi - lo):
                return lo, hi, counts, True
        except (FileNotFoundError, ValueError):
            pass

        counts = run_native_input(executable, request, native_options)
        with TemporaryDirectory(dir=directory) as pending:
            pending_path = Path(pending) / "counts.json"
            pending_path.write_text(json.dumps(counts) + "\n")
            pending_path.replace(checkpoint)
        return lo, hi, counts, False

    counts = [0, 0, 0]
    with ThreadPoolExecutor(max_workers=jobs) as executor:
        futures = []
        lo = start
        while lo < stop:
            hi = min(stop, (lo // chunk_size + 1) * chunk_size)
            futures.append(executor.submit(run_chunk, lo, hi))
            lo = hi
        try:
            for future in as_completed(futures):
                lo, hi, chunk_counts, reused = future.result()
                counts = [total + value for total, value in zip(counts, chunk_counts)]
                visits, unresolved, _ = chunk_counts
                action = "Reused" if reused else "Checked"
                print(f"{action} prefixes [{lo}, {hi}): {visits} visits, "
                      f"{unresolved} unresolved.", flush=True)
        except BaseException:
            for future in futures:
                future.cancel()
            raise
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cap", type=int, required=True)
    parser.add_argument("--horizon", type=int, default=32767)
    parser.add_argument("--charge-cutoff", type=int, default=2**40)
    parser.add_argument("--minimum-a", type=int, default=22)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--native", type=Path, help="compiled GMP search backend")
    parser.add_argument("--native-jobs", type=int, default=1)
    parser.add_argument("--tight-tail", action="store_true",
                        help="use the stronger native tail estimate")
    parser.add_argument("--known-supply", action="store_true",
                        help="assume the supply bounds proved by earlier replays")
    parser.add_argument("--phase-two", action="store_true",
                        help="certify the forest after removing the isolated seed at 17")
    parser.add_argument("--joint-prefix-tail", action="store_true",
                        help="filter initial prefixes by the joint path-start charge bound")
    parser.add_argument("--screen-mersenne-starts", action="store_true",
                        help="strengthen the joint bound for Mersenne path starts")
    parser.add_argument("--screen-other-starts", action="store_true",
                        help="strengthen the joint bound for resource-funded path starts")
    parser.add_argument("--refine-horizon", type=int,
                        help="extend only unresolved tails to this larger horizon")
    parser.add_argument("--prefix-range", nargs=2, type=int, metavar=("START", "STOP"),
                        help="replay the given zero-based slice of the prefix list")
    parser.add_argument("--checkpoint-dir", type=Path,
                        help="resume native chunks from this directory")
    parser.add_argument("--chunk-size", type=int, default=128,
                        help="prefixes per native checkpoint")
    args = parser.parse_args()
    prefix_cutoff = 4095
    if not (2 <= args.cap < CAPACITY and prefix_cutoff <= args.horizon
            and args.charge_cutoff >= prefix_cutoff and args.minimum_a >= 22):
        parser.error("require cap in 2..13, horizons at least 4095 and minimum a at least 22")
    if args.native_jobs < 1 or (args.native_jobs > 1 and not args.native):
        parser.error("multiple jobs require the native backend")
    if (args.tight_tail or args.known_supply) and not args.native:
        parser.error("the stronger estimates require the native backend")
    if args.refine_horizon and (not args.native or args.refine_horizon <= args.horizon):
        parser.error("refinement requires the native backend and a larger horizon")
    if args.checkpoint_dir is not None and (not args.native or args.chunk_size < 1):
        parser.error("checkpointing requires the native backend and a positive chunk size")
    if args.phase_two and (not args.native or args.cap > 12):
        parser.error("the phase-two replay requires a native backend and cap at most 12")
    if (args.screen_mersenne_starts or args.screen_other_starts) and not args.joint_prefix_tail:
        parser.error("path-start screening requires the joint prefix tail bound")

    # Delete upwards from charged vertices above the charge cutoff until
    # the charge is at most cap. At most 14-cap paths suffice.
    loss = Fraction(args.charge_cutoff + 2, args.charge_cutoff)
    upper = MAX_ABUNDANCE * Fraction(17, 18) if args.phase_two else MAX_ABUNDANCE
    minimum = upper / (1 + Fraction(1, 2**args.minimum_a))
    remaining_capacity = CAPACITY - (2 if args.phase_two else 0)
    removed = remaining_capacity - args.cap
    target = minimum / loss**removed
    states = list(prefix_states(prefix_cutoff, args.cap, target, upper,
                                terminal_is_seed=args.phase_two))
    print(f"Cap {args.cap}: {len(states)} prefixes through {prefix_cutoff}.", flush=True)
    if args.joint_prefix_tail:
        from h2_3e19_phase2_joint_prefixes import passes_joint_tail

        states = [state for state in states
                  if passes_joint_tail(state, prefix_cutoff, target, args.screen_mersenne_starts,
                                       args.screen_other_starts)]
        print(f"Joint tail bound retains {len(states)} prefixes.", flush=True)
    start, stop = 0, len(states)
    if args.prefix_range:
        start, stop = args.prefix_range
        if not (0 <= start < stop <= len(states)):
            parser.error("prefix range must be a nonempty slice of the full list")
        print(f"Restricting to prefix indices {start} through {stop - 1}.", flush=True)
    refine_horizon = args.refine_horizon or args.horizon
    supply_bounds = []
    if args.known_supply:
        terminal_charge = 2 if args.phase_two else 0
        supply_bounds = [(2**exponent, minimum - terminal_charge) for exponent, minimum
                         in ((38, 8), (50, 9), (64, 10), (96, 11))
                         if removed == 0 or 2**exponent <= args.charge_cutoff]
    if args.checkpoint_dir is not None:
        parameters = (args.horizon, refine_horizon, target, 0,
                      args.tight_tail, args.cap, supply_bounds, upper)
        counts = run_checkpointed(
            args.native, states, start, stop, parameters,
            args.checkpoint_dir, args.chunk_size, args.native_jobs,
        )
    elif args.native_jobs > 1:
        states = states[start:stop]
        shards = [states[i::args.native_jobs] for i in range(args.native_jobs)]
        with ThreadPoolExecutor(max_workers=args.native_jobs) as executor:
            results = list(executor.map(
                lambda shard: run_native(
                    args.native, shard, args.horizon, refine_horizon, target,
                    args.progress_every, args.tight_tail, args.cap, supply_bounds, upper,
                ), shards,
            ))
        counts = tuple(map(sum, zip(*results)))
    elif args.native:
        counts = run_native(
            args.native, states[start:stop], args.horizon, refine_horizon, target,
            args.progress_every, args.tight_tail, args.cap, supply_bounds, upper,
        )
    else:
        counts = [0, 0]
        for index, (endpoints, remaining, abundance) in enumerate(states[start:stop], 1):
            extend(
                endpoints, remaining, abundance.numerator, abundance.denominator,
                prefix_cutoff, args.horizon, target, counts,
            )
            if args.progress_every and index % args.progress_every == 0:
                print(f"{index}/{stop - start} prefixes: {counts[0]} visits, "
                      f"{counts[1]} unresolved.", flush=True)
    print(f"Horizon {args.horizon}: {counts[0]} visits, {counts[1]} unresolved.")
    if args.refine_horizon:
        print(f"Extended {counts[2]} unresolved tails to {refine_horizon}.")
    if counts[1] == 0 and not args.prefix_range:
        if args.phase_two:
            print(f"No phase-two forest exists with A >= {args.minimum_a}.")
        else:
            print(f"Charge through {args.charge_cutoff} is at least {args.cap + 1}.")


if __name__ == "__main__":
    main()
