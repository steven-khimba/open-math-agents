"""Certify a real abundance gap for two unary paths with 3-adic return."""

import argparse
from fractions import Fraction


SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def candidates(child, after, through, budget):
    """Use child = 1 to start an arm at its terminal."""
    odd_part = child
    for charge in range(budget + 1):
        if 2 * odd_part > through + 1:
            break
        twos = max(1, ((after + 1) // odd_part).bit_length())
        successor = odd_part << twos
        while successor <= through + 1:
            p = successor - 1
            if all(p == q or p % q for q in SMALL_PRIMES) and pow(2, p - 1, p) == 1:
                yield p, charge
            successor *= 2
        odd_part *= 3


def tail(first):
    return Fraction(first + 1, first - 1)


def verify(exponent, state_limit):
    transfer = 3**exponent
    target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
    stack = [((), Fraction(1), exponent - 1, 4)]
    visited = 0
    greatest_horizon = 0

    while stack:
        arms, abundance, budget, last = stack.pop()
        visited += 1
        if visited > state_limit:
            raise RuntimeError(f"3^{exponent}: exceeded {state_limit:,} states")
        gap = target / abundance - 1
        # Two tails starting past the horizon contribute strictly less than 1 + gap.
        horizon = 2 + int(8 / gap)
        greatest_horizon = max(greatest_horizon, horizon)
        options = arms + (1,) * (2 - len(arms))
        first = tuple(
            min((p for p, _ in candidates(child, last, horizon, budget)), default=horizon + 1)
            for child in options
        )
        if abundance * tail(first[0]) * tail(first[1]) < target:
            continue
        for index, child in enumerate(options):
            if index == 1 and child == options[0]:
                continue
            other = options[1 - index]
            other_tail = tail(first[1 - index])
            for p, charge in candidates(child, last, horizon, budget):
                if abundance * tail(p) * other_tail < target:
                    continue
                weight = abundance * Fraction(p + 1, p)
                if weight < target:
                    updated = (p,) if other == 1 else tuple(sorted((p, other)))
                    stack.append((updated, weight, budget - charge, p))

    return visited, greatest_horizon


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=int, nargs="?", default=1)
    parser.add_argument("last", type=int, nargs="?", default=1000)
    parser.add_argument("--state-limit", type=int, default=1_000_000)
    args = parser.parse_args()
    if not 1 <= args.first <= args.last:
        parser.error("Require 1 <= first <= last")
    for exponent in range(args.first, args.last + 1):
        states, horizon = verify(exponent, args.state_limit)
        print(f"3^{exponent}: excluded in {states:,} states, horizon {horizon:,}", flush=True)


if __name__ == "__main__":
    main()
