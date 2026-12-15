"""Replay the remaining unrestricted phase-two forests with the screened prefix bound."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from h2_3e19_charge_replay import bound_parts, native_input, prefix_states, run_checkpointed
from h2_3e19_phase2_joint_prefixes import passes_joint_tail
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE


def proved_prefixes(states, directory, parameters, binary_digest, chunk_size=100, native_options=()):
    """Reuse only closed chunks matching the exact original native input."""
    options_key = json.dumps(native_options).encode() if native_options else b""
    for lo in range(0, len(states), chunk_size):
        hi = min(lo + chunk_size, len(states))
        request = native_input(states[lo:hi], *parameters)
        digest = sha256(binary_digest + options_key + request.encode()).hexdigest()
        checkpoint = directory / f"{lo}-{hi}-{digest}.json"
        try:
            row = json.loads(checkpoint.read_text())
        except (FileNotFoundError, ValueError):
            continue
        if (isinstance(row, list) and len(row) == 3
                and all(type(value) is int and value >= 0 for value in row)
                and row[0] >= hi - lo and row[1] == 0):
            yield from states[lo:hi]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", type=Path, required=True)
    parser.add_argument("--checkpoint-dir", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--reverse", action="store_true", help="process pending prefixes in reverse order")
    parser.add_argument("--chunk-size", type=int, default=25)
    parser.add_argument("--through-power", type=int,
                        help="count high nonroots through 2^POWER and bound the later tail")
    parser.add_argument("--heavy-eleven", action="store_true",
                        help="require retained dyadic cost >=310 with at most eleven nonroots through 2^64")
    parser.add_argument("--reuse-native", type=Path)
    parser.add_argument("--reuse-full", type=Path)
    parser.add_argument("--reuse-joint", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--nonroot-cap", type=int, choices=range(1, 101), metavar="N",
                      help="cap the number of primes above 4095 outside the seed roots")
    mode.add_argument("--exact-seed", action="store_true",
                        help="recognise completed forests by their exact cyclotomic seed")
    parser.add_argument("--reuse-screened", type=Path,
                        help="reuse closed chunks of the screened run with the original binary")
    parser.add_argument("--reuse-screened-native", type=Path)
    args = parser.parse_args()
    if args.chunk_size < 1:
        parser.error("require positive chunk size")
    if args.jobs < 1:
        parser.error("require at least one job")
    if (args.reuse_full or args.reuse_joint) and not args.reuse_native:
        parser.error("reusing previous checkpoints requires their original binary")
    if bool(args.reuse_screened) != bool(args.reuse_screened_native):
        parser.error("provide both the screened checkpoint directory and its original binary")

    upper = PHASE_TWO_ABUNDANCE
    lower = upper / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    if args.through_power is not None:
        if not args.nonroot_cap or args.through_power < 13:
            parser.error("require --nonroot-cap and a cutoff power of at least 13")
        # Each free high endpoint is above a distinct high leaf, which
        # is a nonroot. Small endpoints and unused charge only decrease.
        original = prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True)
        resources = max(len(ep) + charge for ep, charge, _ in original)
        lower /= Fraction(*bound_parts(1 << args.through_power, resources + args.nonroot_cap))
    bounds = [(1 << power, minimum - 2)
              for power, minimum in ((38, 8), (50, 9), (64, 10), (96, 11))
              if args.through_power is None or power <= args.through_power]
    through_64 = args.through_power == 64 and 7 <= args.nonroot_cap <= 10
    if args.heavy_eleven:
        if args.nonroot_cap != 11 or args.through_power != 64:
            parser.error("--heavy-eleven needs --nonroot-cap 11 --through-power 64")
        through_64 = True
    horizon = (1 << (64 if through_64 else 72)) - 1
    parameters = (horizon, (1 << 170) - 1, lower, 0, True, 12, bounds, upper)
    states = list(prefix_states(CUTOFF, 12, lower, upper, terminal_is_seed=True))
    joint = [state for state in states if passes_joint_tail(state, CUTOFF, lower)]
    screened = [state for state in joint if passes_joint_tail(state, CUTOFF, lower, True, True)]

    closed = set()
    if args.reuse_native:
        binary_digest = sha256(args.reuse_native.read_bytes()).digest()
        for original, directory in ((states, args.reuse_full), (joint, args.reuse_joint)):
            if directory is not None:
                closed.update(proved_prefixes(original, directory, parameters, binary_digest))
    if args.reuse_screened is not None:
        previous = [state for state in screened if state not in closed]
        screened_digest = sha256(args.reuse_screened_native.read_bytes()).digest()
        closed.update(proved_prefixes(previous, args.reuse_screened, parameters,
                                      screened_digest, chunk_size=25))
    pending = [state for state in screened if state not in closed]
    print(f"{len(screened)}/{len(states)} screened prefixes. "
          f"{len(screened) - len(pending)} closed by matching prior checkpoints, "
          f"{len(pending)} to replay.", flush=True)
    if args.reverse:
        pending.reverse()
    options = ("--phase-two-exact",) if args.exact_seed else ()
    if args.nonroot_cap:
        mode_name = "--truncated-nonroots" if args.through_power else "--nonroot-cap"
        if through_64:
            mode_name = "--heavy-eleven" if args.heavy_eleven else "--nonroots-through-64"
        options = (mode_name, str(args.nonroot_cap))
    visits, unresolved, refined = run_checkpointed(
        args.native, pending, 0, len(pending), parameters, args.checkpoint_dir, args.chunk_size, args.jobs,
        native_options=options,
    )
    print(f"{visits} visits, {unresolved} unresolved, {refined} refined.", flush=True)


if __name__ == "__main__":
    main()
