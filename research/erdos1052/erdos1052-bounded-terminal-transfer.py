"""Certify binary forest abundance gaps for fixed transfers and terminal caps."""

import argparse
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


THREE_POWER_CAP = Fraction(3673, 2000)
TWO_TERMINAL_GAPS = ((1591, 1596), (1609, 1612), (1627, 1634), (1635, 1636), (1639, 2000))
SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def divisors(n):
    low = [d for d in range(1, isqrt(n) + 1, 2) if n % d == 0]
    return sorted(set(low) | {n // d for d in low})


def child_sets(roots, can_start_tree):
    if can_start_tree:
        yield (), roots
    for count in range(1, len(roots) + 1):
        for children in combinations(roots, count):
            yield children, tuple(root for root in roots if root not in children)


def charges(transfer_divisors, maximum):
    if transfer_divisors is None:
        charge = 1
        while charge <= maximum:
            yield charge
            charge *= 3
    else:
        yield from transfer_divisors


def verify(transfer, terminal_cap, state_limit, target=None, upper=None):
    uniform = transfer is None
    if target is None:
        target = THREE_POWER_CAP if uniform else Fraction(transfer, 1 << (transfer.bit_length() - 1))
    if not 1 < target < 2 or (upper is not None and not target < upper):
        raise ValueError("Require a lower abundance target in (1, 2) below the upper endpoint")
    stack = [((), 0, transfer, Fraction(1), 4 if uniform else 2)]
    transfer_divisors = None if uniform else divisors(transfer)
    excluded_factor = 3 if uniform else transfer
    visited = 0
    greatest_horizon = 0

    while stack:
        roots, leaves, budget, weight, last = stack.pop()
        visited += 1
        if visited > state_limit:
            raise RuntimeError(f"Transfer {transfer}: exceeded {state_limit:,} states")
        paths = len(roots) + terminal_cap - leaves
        ratio = target / weight
        gap = ratio - 1
        horizon = 2 + int(4 * paths / gap)
        greatest_horizon = max(greatest_horizon, horizon)
        assert weight * Fraction(horizon + 1, horizon - 1)**paths < target

        for children, retained in child_sets(roots, leaves < terminal_cap):
            child_product = prod(children)
            for charge in charges(transfer_divisors, (horizon + 1) // (2 * child_product)):
                odd_part = child_product * charge
                if 2 * odd_part > horizon + 1:
                    break
                if not uniform and budget % charge:
                    continue
                twos = max(1, ((last + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    p = successor - 1
                    if ratio.denominator * (p + 1)**paths < ratio.numerator * (p - 1)**paths:
                        break
                    if (gcd(p, excluded_factor) == 1
                            and all(p == q or p % q for q in SMALL_PRIMES)
                            and pow(2, p - 1, p) == 1):
                        abundance = weight * Fraction(p + 1, p)
                        if upper is not None and abundance >= upper:
                            successor *= 2
                            continue
                        if (uniform or upper is not None) and abundance >= target:
                            raise AssertionError(f"Abundance cap reached at {p}: {abundance}")
                        if abundance < target:
                            next_roots = (*retained, p)
                            next_leaves = leaves + (not children)
                            next_budget = None if uniform else budget // charge
                            stack.append((next_roots, next_leaves, next_budget, abundance, p))
                    successor *= 2

    return visited, greatest_horizon


def verify_mantissa_gaps(maximum_exponent, state_limit, *, terminal_cap=2, bounded_return=False):
    resolution = 1 << 80
    visited = 0
    greatest_horizon = 0
    for exponent in range(1, maximum_exponent + 1):
        transfer = 3**exponent
        mantissa = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        grid = int(resolution * mantissa)
        lower = Fraction(grid - 1, resolution)
        upper = Fraction(grid + 2, resolution)
        try:
            count, horizon = verify(transfer if bounded_return else None, terminal_cap,
                                    state_limit, lower, upper)
        except (RuntimeError, AssertionError) as error:
            raise RuntimeError(f"Mantissa gap failed for exponent {exponent}") from error
        visited += count
        greatest_horizon = max(greatest_horizon, horizon)
    return visited, greatest_horizon


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("last", type=int, nargs="?", default=10_001)
    parser.add_argument("--first", type=int, default=3)
    parser.add_argument("--terminals", type=int, default=2)
    parser.add_argument("--state-limit", type=int, default=1_000_000)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--uniform-three-power", action="store_true",
                        help="Prove a uniform abundance cap for three terminals and any 3-adic return")
    mode.add_argument("--pure-prime-layer", action="store_true",
                        help="Check the pure prime-index layer gaps for k = 1, 2, 4")
    mode.add_argument("--uniform-two-terminal-gaps", action="store_true",
                      help="Check the fixed gaps with two terminals and any 3-adic return")
    mode.add_argument("--three-power-mantissa-gaps", type=int, metavar="EXPONENT",
                      help="Check two-terminal gaps at mantissas up to this exponent")
    mode.add_argument("--three-terminal-mantissa-gaps", action="store_true",
                      help="Check bounded 3-adic return for three terminals through exponent 12")
    mode.add_argument("--pure-cross-layer-gap", action="store_true",
                      help="Check the two-terminal gap around 4/3 for a pure cross layer")
    args = parser.parse_args()
    if args.three_terminal_mantissa_gaps:
        count, horizon = verify_mantissa_gaps(12, args.state_limit, terminal_cap=3, bounded_return=True)
        print(f"Three-terminal mantissa gaps through exponent 12: {count:,} states, horizon {horizon:,}")
        return
    if args.pure_cross_layer_gap:
        center, width = Fraction(4, 3), Fraction(1, 1 << 80)
        count, horizon = verify(None, 2, args.state_limit, center - width, center + width)
        print(f"Two-terminal gap at 4/3: {count:,} states, horizon {horizon:,}")
        return
    if args.uniform_two_terminal_gaps:
        for start, stop in TWO_TERMINAL_GAPS:
            lower, upper = Fraction(start, 1000), Fraction(stop, 1000)
            count, horizon = verify(None, 2, args.state_limit, lower, upper)
            print(f"Gap [{lower}, {upper}): {count:,} states, horizon {horizon:,}")
        return
    if args.three_power_mantissa_gaps is not None:
        if args.three_power_mantissa_gaps < 1:
            parser.error("Require a positive mantissa exponent limit")
        count, horizon = verify_mantissa_gaps(args.three_power_mantissa_gaps, args.state_limit)
        print(f"Mantissa gaps through exponent {args.three_power_mantissa_gaps:,}: "
              f"{count:,} states, horizon {horizon:,}")
        return
    if args.pure_prime_layer:
        for k in (1, 2, 4):
            states, horizon = verify(1, 3, args.state_limit, Fraction(2**k + 1, 2**k))
            print(f"Pure prime-index layer, k={k}: {states:,} states, horizon {horizon:,}")
        return
    if args.uniform_three_power:
        states, horizon = verify(None, 3, args.state_limit)
        print(f"Abundance below {THREE_POWER_CAP} in {states:,} states, horizon {horizon:,}")
        return
    if not 3 <= args.first <= args.last or args.first % 2 == 0 or args.terminals < 1:
        parser.error("Require 3 <= first <= last, odd first, and a positive terminal cap")
    for transfer in range(args.first, args.last + 1, 2):
        states, horizon = verify(transfer, args.terminals, args.state_limit)
        print(f"{transfer}: excluded in {states:,} states, horizon {horizon:,}", flush=True)


if __name__ == "__main__":
    main()
