"""Exact abundance-gap certificate for the binary transfer 243.

This adapts the existing bounded-terminal forest enumeration and records
all rational upper bounds at which a true forest can leave the search.
"""

import argparse
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Run without Python optimisation: certificate assertions are required')

lib = runpy.run_path(str(Path(__file__).with_name('erdos1052-bounded-terminal-transfer.py')))
child_sets, charges, divisors = lib['child_sets'], lib['charges'], lib['divisors']
small_primes = lib['SMALL_PRIMES']


def verify(terminal_cap: int, state_limit: int, exclude_residual: bool) -> tuple[int, int, Fraction, int]:
    transfer = 243
    target = Fraction(transfer, 128)
    excluded_factor = transfer * (31 * 61 if exclude_residual else 1)
    transfer_divisors = divisors(transfer)
    stack = [((), 0, transfer, Fraction(1), 2)]
    min_gap = target - 1
    visited = 0
    greatest_horizon = 0
    while stack:
        roots, leaves, budget, weight, last = stack.pop()
        visited += 1
        if visited > state_limit:
            raise RuntimeError(f'exceeded {state_limit:,} states')
        paths = len(roots) + terminal_cap - leaves
        ratio = target / weight
        horizon = 2 + int(4 * paths / (ratio - 1))
        greatest_horizon = max(greatest_horizon, horizon)
        tail_cap = weight * Fraction(horizon + 1, horizon - 1) ** paths
        assert tail_cap < target
        min_gap = min(min_gap, target - weight, target - tail_cap)
        for children, retained in child_sets(roots, leaves < terminal_cap):
            child_product = prod(children)
            for charge in charges(transfer_divisors, (horizon + 1) // (2 * child_product)):
                odd_part = child_product * charge
                if 2 * odd_part > horizon + 1:
                    break
                if budget % charge:
                    continue
                twos = max(1, ((last + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    p = successor - 1
                    if ratio.denominator * (p + 1) ** paths < ratio.numerator * (p - 1) ** paths:
                        break_cap = weight * Fraction(p + 1, p - 1) ** paths
                        assert break_cap < target
                        min_gap = min(min_gap, target - break_cap)
                        break
                    if (gcd(p, excluded_factor) == 1
                            and all(p == q or p % q for q in small_primes)
                            and pow(2, p - 1, p) == 1):
                        abundance = weight * Fraction(p + 1, p)
                        if abundance < target:
                            stack.append(((*retained, p), leaves + (not children),
                                          budget // charge, abundance, p))
                    successor *= 2
    ratio_bound = target / min_gap
    integer_bound = ratio_bound.numerator // ratio_bound.denominator
    assert integer_bound >= 2
    a_bound = (integer_bound - 1).bit_length() - 1
    return visited, greatest_horizon, min_gap, a_bound


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--terminals', type=int, default=5)
    parser.add_argument('--state-limit', type=int, default=200_000)
    parser.add_argument('--exclude-residual', action='store_true',
                        help='exclude 31 and 61 from binary rows; valid for this specified residual core')
    args = parser.parse_args()
    if args.terminals < 1:
        parser.error('terminal cap must be positive')
    states, horizon, gap, bound = verify(args.terminals, args.state_limit, args.exclude_residual)
    if args.terminals == 5 and not args.exclude_residual:
        assert states == 149_105 and horizon == 596_490_394_104_994 and bound == 50
    if args.terminals == 6 and not args.exclude_residual:
        assert states == 1_693_734 and horizon == 12_361_767_433_361_896 and bound == 59
        assert gap == Fraction(
            309696343321589995922746601614699466961978840232130145005625811853360633290783799535,
            118473107876543676579242609371414142043960018670783204472490490767796120623902912166192280161656998528,
        )
    if args.terminals == 7 and args.exclude_residual:
        assert states == 333_011 and horizon == 118_991_028_711_475_026 and bound == 56
        assert gap == Fraction(
            11036861707965542440756053133442409008531726833857339805836374899799476831294764589654666534969,
            676122016823721952511893312094039952878907529132445356081218254618783658884504990687737618678033337145278763392,
        )
    if args.terminals == 8 and args.exclude_residual:
        assert states == 1_083_283 and horizon == 1_324_722_487_473_013_031 and bound == 62
        assert gap == Fraction(
            172318260707684540513799528860479835789472834066945508498520529359902859440949037653712167229634341507446955852939491217,
            744282853678701125485291650698683821005226974778076223163827791783983472661310035793369419910138694976769391380825404902889743035355313536,
        )
    print(f'terminal cap={args.terminals}; states={states:,}; horizon={horizon:,}')
    print(f'exact minimum gap={gap}')
    print(f'binary exponent a<={bound}')


if __name__ == '__main__':
    main()
