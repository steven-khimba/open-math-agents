"""Certify capped unary forests after deleting visible returns of powers of 5."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


FIRST_EXPONENT = 5
LAST_EXPONENT = 100
TERMINAL_CAP = 3


def unary_gap(lower, upper, budget, next_with_charge, pure_vertices, could_be_prime):
    # Simple 3, if present, must be the first row and consumes no return to 5.
    stack = [(3, Fraction(1), (), budget, 0), (3, Fraction(4, 3), (3,), budget, 1)]
    stack = [state for state in stack if state[1] < upper]
    visited = 0
    while stack:
        last, abundance, roots, charge, terminals = stack.pop()
        visited += 1
        if abundance >= lower:
            return None

        cutoff = max(last, int(abundance / (upper - abundance)))
        # A future chain can start at a visible root or consume one unseen terminal.
        coefficient = 2 * (len(roots) + TERMINAL_CAP - terminals)
        horizon = int(Fraction(coefficient) / (1 - abundance / lower)) + 1
        if horizon <= cutoff:
            continue

        candidate_budget = charge
        if candidate_budget is None:
            # A row <= horizon that spends k copies needs 2 * 5**k <= horizon + 1.
            candidate_budget = 0
            least_successor = 10
            while least_successor <= horizon + 1:
                candidate_budget += 1
                least_successor *= 5
        candidates = next_with_charge(roots, candidate_budget, cutoff, horizon, pure_vertices,
                                      could_be_prime, 5)
        for prime, children, remaining_charge in candidates:
            if len(children) > 1 or (not children and terminals == TERMINAL_CAP):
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
