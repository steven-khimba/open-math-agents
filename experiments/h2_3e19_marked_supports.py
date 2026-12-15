"""Screen the desk's small prefixes with a joint path-start charge bound."""

import argparse
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import subprocess

from sympy import isprime

from h2_3e19_charge_replay import native_input
from h2_3e19_fermat_replay import ROWS as EARLY_PHASES, verify as verify_early_phase
from h2_3e19_forced_terminal import FIXED_SIMPLE
from h2_3e19_large_fermat_roots import possible_negative_factors
from h2_3e19_support_replay import MAX_ABUNDANCE, supports, tail_ceiling
from h2_fermat_partial_collisions import verify as verify_partial_phase


SCALE = 1 << 48
MIN_HEIGHT = 20


def roundup(numerator, denominator):
    return (numerator + denominator - 1) // denominator


@lru_cache(maxsize=131072)
def least_start(cutoff, odd_part):
    successor = 2 * odd_part
    while successor < cutoff + 2:
        successor *= 2
    # Scan a finite number of possible starts. If all fail, the
    # next untested start is still a valid lower bound.
    for _ in range(6):
        if successor - 1 not in FIXED_SIMPLE and isprime(successor - 1):
            break
        successor *= 2
    return successor - 1


@lru_cache(maxsize=131072)
def start_excess(cutoff, odd_part):
    return roundup(2 * SCALE, least_start(cutoff, odd_part) - 1)


def mersenne_excess(cutoff):
    exponent = (cutoff + 1).bit_length()
    return roundup(8 * SCALE, 3 * ((1 << (exponent | 1)) - 2))


def independent_excess(cutoff, endpoints, charge):
    excess = mersenne_excess(cutoff)
    for prime in endpoints:
        modulus = 2 * prime
        successor = modulus * roundup(cutoff + 2, modulus)
        excess += roundup(2 * SCALE, successor - 2)
    charge_cost = max((roundup(start_excess(cutoff, 3**j), j)
                       for j in range(1, charge + 1)), default=0)
    return excess + charge * charge_cost


@lru_cache(maxsize=32768)
def joint_excess(cutoff, endpoints, charge, start_bound=start_excess):
    products = [1]
    for prime in endpoints:
        products += [value * prime for value in products]
    weights = [
        [start_bound(cutoff, product * 3**j) if mask or j else 0
         for j in range(charge + 1)]
        for mask, product in enumerate(products)
    ]

    @lru_cache(maxsize=None)
    def best(mask, budget):
        if not mask:
            return max((weights[0][j] + best(0, budget - j)
                        for j in range(1, budget + 1)), default=0)
        first = mask & -mask
        remaining = mask ^ first
        bound = best(remaining, budget)
        subset = remaining
        while True:
            start = subset | first
            rest = remaining ^ subset
            bound = max(bound, max(weights[start][j] + best(rest, budget - j)
                                   for j in range(budget + 1)))
            if not subset:
                return bound
            subset = (subset - 1) & remaining

    excess = mersenne_excess(cutoff) + best(len(products) - 1, charge)
    best.cache_clear()
    return excess


def reaches(abundance, excess, target):
    return excess >= SCALE or abundance * SCALE >= target * (SCALE - excess)


def certify_root_floor(power, native=None):
    if power <= MIN_HEIGHT + 2:
        return
    early = {height: (root, collision) for height, root, collision in EARLY_PHASES}
    ledger = Path(__file__).with_name("reports") / "h2_3e19_fermat_512.json"
    partial = {record["phase"]: record for record in json.loads(ledger.read_text())
               if record["e"] == 19 and record.get("odd_divisor", 1) == 1}
    floor = 1 << power
    if native is None:
        candidate_heights = (
            height for height in range(MIN_HEIGHT, power - 2)
            if next(possible_negative_factors(height, floor), None) is not None
        )
    else:
        result = subprocess.run([str(native.resolve()), str(MIN_HEIGHT), str(power)],
                                stdout=subprocess.PIPE, text=True, check=True)
        candidate_heights = set()
        for line in result.stdout.splitlines():
            height, candidate = map(int, line.split())
            if not (MIN_HEIGHT <= height < power - 2 and 1 < candidate < floor
                    and candidate % (1 << (height + 2)) == 1 and candidate % 3 == 2
                    and pow(2, 1 << height, candidate) == candidate - 1):
                raise ValueError(f"invalid Fermat factor screen row: {line}")
            candidate_heights.add(height)
    for height in sorted(candidate_heights):
        if height in early:
            verify_early_phase(1 << height, *early[height])
        elif height in partial:
            verify_partial_phase(partial[height])
        else:
            raise ValueError(f"the proposed floor leaves candidates at height {height}")


def replay_prefixes(args, cutoff, states, target):
    progress = 5 if len(states) <= 128 else 50
    bounds = [(1 << power, count) for power, count in ((38, 8), (50, 9))
              if args.root_floor_power >= power]
    request = native_input(
        [state for _, state in states], args.horizon, args.refine_horizon,
        target, progress, True, 13, bounds,
    )
    run = subprocess.run(
        [str(args.native.resolve()), "--first-unresolved", str(cutoff)],
        input=request, stdout=subprocess.PIPE, text=True, check=True,
    )
    counts = [tuple(map(int, line.split())) for line in run.stdout.splitlines()]
    assert len(counts) == len(states) and all(len(row) == 3 for row in counts)
    remaining = [support for (support, _), (_, unresolved, _) in zip(states, counts)
                 if unresolved]
    print(f"{cutoff}: {len(remaining)} supports remain after "
          f"{sum(row[0] for row in counts)} native visits.", flush=True)
    if args.output is not None:
        args.output.write_text(json.dumps(remaining) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-cutoff", type=int, choices=(511, 1023, 2047, 4095), default=4095)
    parser.add_argument("--native", type=Path, help="extend each surviving prefix at max cutoff")
    parser.add_argument("--horizon", type=int, default=(1 << 25) - 1)
    parser.add_argument("--refine-horizon", type=int, default=(1 << 35) - 1)
    parser.add_argument("--root-floor-power", type=int, default=22,
                        help="certify a stronger lower bound on the deleted seed root")
    parser.add_argument("--root-screen", type=Path, help="native backend for the Fermat factor screen")
    parser.add_argument("--output", type=Path, help="write the supports left by native replay")
    args = parser.parse_args()
    if args.native and not args.max_cutoff <= args.horizon <= args.refine_horizon:
        parser.error("require cutoff <= horizon <= refinement horizon")
    if args.output and not args.native:
        parser.error("support output requires a native replay")
    if args.root_floor_power < MIN_HEIGHT + 2:
        parser.error("root floor power must be at least 22")
    floor = 1 << args.root_floor_power
    try:
        certify_root_floor(args.root_floor_power, args.root_screen)
    except ValueError as exc:
        parser.error(str(exc))
    target = MAX_ABUNDANCE / (1 + Fraction(1, 2**257)) / (1 + Fraction(1, floor))
    print(f"Marked root floor: 2^{args.root_floor_power}.", flush=True)
    prefixes = list(supports(127, {17}))
    selected = [frozenset(prefixes[i][0]) for i in (81, 88)]
    assert selected == [frozenset({17, 47, 53, 71, 127}),
                        frozenset({17, 47, 53, 67, 127})]
    cutoffs = (args.max_cutoff,) if args.native else (511, 1023, 2047, 4095)
    for cutoff in cutoffs:
        raw = simple = split = joint = 0
        states = []
        for prefix in selected:
            for support, endpoints, left, abundance in supports(cutoff, prefix | {383}, prefix):
                if left == 0:
                    continue
                raw += 1
                charge = left - 1
                if abundance * tail_ceiling(cutoff, len(endpoints), charge) < target:
                    continue
                simple += 1
                endpoints = tuple(sorted(endpoints))
                if not reaches(abundance, independent_excess(cutoff, endpoints, charge), target):
                    continue
                split += 1
                if reaches(abundance, joint_excess(cutoff, endpoints, charge), target):
                    joint += 1
                    if args.native:
                        states.append((support, (endpoints, charge, abundance)))
        print(f"{cutoff}: {raw} marked prefixes, {simple} coarse, "
              f"{split} per-resource, {joint} joint.", flush=True)
        if args.native:
            replay_prefixes(args, cutoff, states, target)
        if cutoff == args.max_cutoff:
            break


if __name__ == "__main__":
    main()
