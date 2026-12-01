"""Experimental exact-budget, uncapped-terminal gap search at transfer 243."""

from fractions import Fraction
from functools import cache
from math import prod
from pathlib import Path
from runpy import run_path
import argparse

BASE = Path(__file__).resolve().parent
tail = run_path(str(BASE / "erdos1052-uncapped-terminal-tail.py"))
helper = run_path(str(BASE / "erdos1052-pure-forest-gap.py"))
smooth = run_path(str(BASE / "erdos1052-unbounded-return-forests.py"))["smooth_numbers"]
could_be_prime = helper["could_be_prime"]
terminal_next = tail["make_next_rows"]((3,), smooth, could_be_prime, (31, 61))
terminal_deficit = tail["make_terminal_deficit"]((3,), terminal_next)
bounded_children = tail["bounded_children"]


def charges(budget: int):
    value = 1
    while budget % value == 0:
        yield value
        value *= 3


def next_rows(roots, budget, cutoff, horizon):
    for child_product, children in bounded_children(roots, (horizon + 1) // 2):
        for charge in charges(budget):
            odd = child_product * charge
            power = max(1, ((cutoff + 1) // odd).bit_length())
            successor = odd << power
            while successor <= horizon + 1:
                prime = successor - 1
                if prime not in (3, 31, 61) and could_be_prime(prime):
                    yield prime, children, charge
                successor *= 2


def verify(lower: Fraction, upper: Fraction, state_limit: int):
    if not __debug__:
        raise RuntimeError("Run without Python optimisation: certificate assertions are required")
    stack = [(3, Fraction(1), (), 243, ())]
    visited = 0
    greatest_horizon = 0
    greatest_roots = 0
    while stack:
        last, abundance, roots, budget, rows = stack.pop()
        visited += 1
        if visited > state_limit:
            return "LIMIT", visited, greatest_horizon, greatest_roots, abundance, rows
        if abundance >= lower:
            return "HIT", visited, greatest_horizon, greatest_roots, abundance, rows
        cutoff = max(last, int(abundance / (upper - abundance)))
        deficit = 1 - abundance / lower
        power = (cutoff + 1).bit_length()
        if Fraction(2 * len(roots), cutoff + 1) + terminal_deficit(power - 1) < deficit:
            continue
        while Fraction(2 * len(roots), 1 << power) + terminal_deficit(power) >= deficit:
            power += 1
        horizon = (1 << power) - 2
        greatest_horizon = max(greatest_horizon, horizon)
        greatest_roots = max(greatest_roots, len(roots))
        for prime, children, charge in next_rows(roots, budget, cutoff, horizon):
            new_abundance = abundance * Fraction(prime + 1, prime)
            if new_abundance < upper:
                remaining = tuple(child for child in roots if child not in children)
                stack.append((prime, new_abundance, (*remaining, prime), budget // charge,
                              (*rows, (prime, children, charge))))
    return "GAP", visited, greatest_horizon, greatest_roots, None, ()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--den", type=int, default=10**18)
    parser.add_argument("--states", type=int, default=10_000_000)
    args = parser.parse_args()
    target = Fraction(243, 128)
    result = verify(target - Fraction(1, args.den), target, args.states)
    if args.den == 10**18 and args.states >= 3_766_907:
        assert result == ("GAP", 3_766_907, (1 << 65) - 2, 11, None, ()), result
        print("uncapped D=243 gap of 1e-18 verified", flush=True)
    else:
        print(result, flush=True)
