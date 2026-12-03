"""Upper envelopes for the first six leaves after the charged Fermat root is removed."""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic"))
from check_q3_e19_t2_prime_leaves import survives_compositeness_tests

LANE = Fraction(6561, 4096)
LOW = LANE - Fraction(1, 2**90)
FORBIDDEN = {3, 5, 7, 11, 17, 19, 67, 83, 331, 661}
BUDGET = 5
UNARY = ((2, 0), (4, 0), (6, 1), (8, 0), (12, 1), (16, 0), (18, 2))
PROFILE_DEPTH = 4


def weight(p):
    return Fraction(p+1, p)


def path_cap(p):
    return Fraction(p+1, p-1)


@lru_cache(maxsize=None)
def path_profile(p, depth):
    if depth == 0:
        return (path_cap(p),) * (BUDGET+1)
    upper = [path_cap(22*p-1)] * (BUDGET+1)
    for multiplier, cost in UNARY:
        parent = multiplier*p-1
        if parent in FORBIDDEN or not survives_compositeness_tests(parent):
            continue
        after = path_profile(parent, depth-1)
        for budget in range(cost, BUDGET+1):
            upper[budget] = max(upper[budget], after[budget-cost])
    return tuple(weight(p)*cap for cap in upper)


def convolve(left, right):
    return tuple(
        max(left[cost]*right[budget-cost] for cost in range(budget+1))
        for budget in range(BUDGET+1)
    )


def optional_leaf(previous, p, charge):
    profile = path_profile(p, PROFILE_DEPTH)
    return tuple(
        max([previous[budget]] + [
            previous[budget-charge-cost]*profile[cost] for cost in range(budget-charge+1)
        ])
        for budget in range(BUDGET+1)
    )


def main():
    leaves = {}
    for charge in range(BUDGET+1):
        for exponent in range(1, 128):
            p = (3**charge << exponent)-1
            if p in FORBIDDEN or (charge and p >= 2**95):
                continue
            if survives_compositeness_tests(p):
                leaves[p] = charge

    # Neutral primes with larger exponents have odd exponents at least 129.
    geometric_log_tail = Fraction(8, 3*(2**129-2))
    suffix = {}
    profile = (1/(1-geometric_log_tail),) * (BUDGET+1)
    for p, charge in sorted(leaves.items(), reverse=True):
        suffix[p] = profile
        profile = optional_leaf(profile, p, charge)

    initial = convolve(path_profile(11, PROFILE_DEPTH), path_profile(19, PROFILE_DEPTH))
    ordered = sorted(leaves)
    prefixes = [((), 0, initial)]
    for cutoff, inclusive in [(154, False), (1223, False), (2**44, True), (2**59, True)]:
        next_prefixes = []
        for prefix, spent, old_profile in prefixes:
            for p in ordered:
                charge = leaves[p]
                if (prefix and p <= prefix[-1]) or p > cutoff or (p == cutoff and not inclusive):
                    continue
                total = spent + charge
                if total > BUDGET:
                    continue
                profile = convolve(old_profile, path_profile(p, PROFILE_DEPTH))
                upper = weight(5)*convolve(profile, suffix[p])[BUDGET-total]
                if upper >= LOW:
                    next_prefixes.append((prefix+(p,), total, profile))
        prefixes = next_prefixes
        if cutoff in (154, 1223):
            print("rank", 3 if cutoff == 154 else 4, "prefixes", len(prefixes))
        else:
            print("rank", 5 if cutoff == 2**44 else 6, "prefixes", len(prefixes),
                  "largest last leaf", max(row[-1] for row, _, _ in prefixes))
        if cutoff == 1223:
            pairs = [row for row, _, _ in prefixes]
            assert pairs == [(23, 31), (23, 47), (23, 53), (23, 71), (31, 47), (31, 53), (31, 71)]
            for row in pairs:
                print("pair", *row)
        if cutoff == 2**44:
            assert len(prefixes) == 50
            assert max(row[-1] for row, _, _ in prefixes if row[:2] != (23, 31)) == 191
        if cutoff == 2**59:
            assert len(prefixes) == 503
            assert len({row[:3] for row, _, _ in prefixes}) == 49
            assert max(row[-1] for row, _, _ in prefixes) == 108086391056891903
    for row, _, _ in prefixes:
        print("six", *row)


if __name__ == "__main__":
    main()
