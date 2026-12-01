"""Certify capped unary forests after deleting visible returns of powers of 5."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


FIRST_EXPONENT = 5
LAST_EXPONENT = 100
TERMINAL_CAP = 3


def unary_gap(lower, upper, budget, next_with_charge, pure_vertices, could_be_prime):
    return forest_gap(lower, upper, budget, next_with_charge, pure_vertices,
                      could_be_prime, base=5, terminal_cap=TERMINAL_CAP,
                      allow_forks=False)


def forest_gap(lower, upper, budget, next_with_charge, pure_vertices, could_be_prime,
               *, base, terminal_cap, allow_forks):
    def next_rows(roots, charge, cutoff, horizon):
        candidate_budget = charge
        if candidate_budget is None:
            # A row <= horizon that spends k copies needs 2 * base**k <= horizon + 1.
            candidate_budget = 0
            least_successor = 2 * base
            while least_successor <= horizon + 1:
                candidate_budget += 1
                least_successor *= base
        return next_with_charge(roots, candidate_budget, cutoff, horizon, pure_vertices,
                                could_be_prime, base)

    return bounded_forest_gap(lower, upper, budget, next_rows, omit_three=(base == 3),
                              terminal_cap=terminal_cap, allow_forks=allow_forks)


def bounded_forest_gap(lower, upper, budget, next_rows, *, omit_three, terminal_cap, allow_forks):
    stack = [(3, Fraction(1), (), budget, 0)]
    # Simple 3, when permitted, is the first row and is pure.
    if not omit_three and terminal_cap and Fraction(4, 3) < upper:
        stack.append((3, Fraction(4, 3), (3,), budget, 1))
    visited = 0
    while stack:
        last, abundance, roots, charge, terminals = stack.pop()
        visited += 1
        if abundance >= lower:
            return None

        cutoff = max(last, int(abundance / (upper - abundance)))
        # Each leaf of the unseen forest has a visible child or is a new terminal.
        coefficient = 2 * (len(roots) + terminal_cap - terminals)
        horizon = int(Fraction(coefficient) / (1 - abundance / lower)) + 1
        if horizon <= cutoff:
            continue

        for prime, children, remaining_charge in next_rows(roots, charge, cutoff, horizon):
            if (not allow_forks and len(children) > 1) or (not children and terminals == terminal_cap):
                continue
            weight = abundance * Fraction(prime + 1, prime)
            if weight < upper:
                remaining = tuple(child for child in roots if child not in children)
                budget_after = remaining_charge if charge is not None else None
                stack.append((prime, weight, (*remaining, prime), budget_after,
                              terminals + int(not children)))
    return visited


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    helpers = run_path(str(directory / 'erdos1052-pure-forest-gap.py'))
    charged = run_path(str(directory / 'erdos1052-semiprime-three-intervals.py'))
    for exponent in range(FIRST_EXPONENT, LAST_EXPONENT + 1):
        transfer = 5**exponent
        target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        for bits in (32, 48, 64, 80):
            visited = unary_gap(target - Fraction(1, 1 << bits), target, exponent - 2,
                                charged['next_with_charge'], helpers['next_vertices'],
                                helpers['could_be_prime'])
            if visited is not None:
                print(f'5^{exponent}: rejected at width 2^-{bits} ({visited:,} states).', flush=True)
                break
        else:
            raise AssertionError(f'No certified one-sided gap for 5^{exponent}.')


if __name__ == '__main__':
    verify()
