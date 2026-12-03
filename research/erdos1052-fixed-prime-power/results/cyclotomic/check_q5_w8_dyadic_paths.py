from fractions import Fraction
from functools import cache

from check_isolated_three_charge_cap import allowed_charge_starts
from check_q5_high_height_allocation import closure, factors, path_cap
from check_high_height_gain_allocation import NEUTRAL_TAIL, normalized_power


Q = 5
W = 8
CUTOFF = 10_000
SMALL_SIEVE = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


@cache
def path_with_span(p, remaining, other_child_floor):
    """Cap a neutral continuation from p with the given remaining span."""
    current = Fraction(p+1, p)
    if not remaining:
        return current
    best = Fraction(1)
    for spend in (1, 3):
        successor = 2**spend*p-1
        if spend > remaining or successor == Q:
            continue
        if any(successor % d == 0 and successor != d for d in SMALL_SIEVE):
            continue
        best = max(best, path_with_span(successor, remaining-spend, other_child_floor))
    next_label = min(2*other_child_floor, 32)*p-1
    scale = 2**(remaining-1)
    generic = Fraction((next_label+1)*scale, (next_label-1)*scale+1)
    return current * max(best, generic)


def core_cap_without_19(span, eligible):
    starts = [(7, 3), (31, 5), (127, 7), (8191, 13)]
    starts += [(p, factors(p+1)[2]) for p in eligible if 19 not in closure(p)]
    values = [Fraction(CUTOFF+1, CUTOFF)**cost for cost in range(span+1)]
    for p, local_cost in starts:
        updated = values[:]
        other_child_floor = 31 if 7 in closure(p) else 7
        for budget in range(local_cost, span+1):
            for allocation in range(local_cost, budget+1):
                candidate = values[budget-allocation] * path_with_span(
                    p, allocation-local_cost, other_child_floor,
                )
                updated[budget] = max(updated[budget], candidate)
        values = updated
    return values[span]


def binary_cap_without_7_or_19(eligible):
    values = [Fraction(CUTOFF+2, CUTOFF)**cost for cost in range(W+1)]
    for p in eligible:
        if closure(p) & {7, 19}:
            continue
        charge = factors(p+1)[Q]
        cap = path_cap(p, 6)
        values = [
            max(value, values[budget-charge]*cap) if budget >= charge else value
            for budget, value in enumerate(values)
        ]
    neutral = Fraction(224, 213) * Fraction(112, 111) * NEUTRAL_TAIL
    assert path_cap(31, 6) <= Fraction(224, 213)
    assert path_cap(127, 6) <= Fraction(112, 111)
    return values[W] * neutral


if __name__ == "__main__":
    R, D, Q_power = normalized_power(Q, W)
    assert D == 18 and Fraction(3, 4)*R < Fraction(8, 7)
    candidates = allowed_charge_starts(Q, CUTOFF)
    core_cap = core_cap_without_19(D, candidates)
    binary_cap = binary_cap_without_7_or_19(candidates)
    assert core_cap < 2/R / (1 + Fraction(1, Q_power))
    assert binary_cap < Fraction(3,4)*R / (1 + Fraction(1, 2**14))
    print("q5 w8: ordinary 19 is required in both packets")
    print("core cap", core_cap)
    print("binary cap, after removing isolated 3", binary_cap)
