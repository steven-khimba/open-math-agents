from fractions import Fraction
from functools import cache
from math import isqrt, prod

from check_internal_three_supplier import full_gain_lower, positive_pool_cap

from check_high_height_gain_allocation import (
    BINARY_THREE,
    MAX_CHARGE,
    NEUTRAL_CONTROLS,
    NEUTRAL_TAIL,
    assignments,
    could_reach,
    normalized_power,
)


Q = 257
FIRST_CHARGED = 1027
STEP = 1542
PREFIX = 4


def charged_progression(index):
    return FIRST_CHARGED + STEP * index


@cache
def is_prime(p):
    return p > 1 and all(p % divisor for divisor in range(2, isqrt(p) + 1))


def merge(intervals):
    merged = []
    for lower, upper in sorted(intervals):
        if merged and lower <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(upper, merged[-1][1]))
        else:
            merged.append((lower, upper))
    return merged


@cache
def path_bands(p, depth):
    initial = Fraction(p+1, p)
    if not depth:
        return [(initial, Fraction(p+1, p-1))]
    nexts = (4*p-1,) if p % 3 == 2 else (2*p-1, 8*p-1)
    threshold = 14*p-1
    intervals = [(initial, initial * Fraction(threshold+1, threshold-1))]
    for other in nexts:
        if other != Q and is_prime(other):
            intervals.extend(
                (initial * lo, initial * hi) for lo, hi in path_bands(other, depth - 1)
            )
    return merge(intervals)


def validate_small_supplier_claim():
    _, maximum_core_span, _ = normalized_power(Q, MAX_CHARGE)
    neutral = NEUTRAL_TAIL * prod(cap for _, cap, _ in NEUTRAL_CONTROLS)
    charged = prod(
        Fraction(charged_progression(j)+1, charged_progression(j)-1)
        for j in range(MAX_CHARGE + maximum_core_span)
    )
    minimum_gain = 2 / ((1 + Fraction(1, 256)) * (1 + Fraction(1, Q)))
    cap_from_23 = Fraction(4, 3) * Fraction(24, 23) * Fraction(92, 90)
    assert cap_from_23 == Fraction(64, 45)
    charged_supplier_cap = Fraction(4, 3) * Fraction(2*Q, 2*Q-2)
    assert 1 < charged_supplier_cap < cap_from_23
    assert neutral * charged * cap_from_23 < minimum_gain
    assert positive_pool_cap(Q) * Fraction(28, 25) < full_gain_lower(Q)
    assert Q % 5 == 2


def verify_a8():
    states = [(frozenset(), frozenset(), 0, Fraction(1))]
    for p in range(3, 128, 2):
        if not is_prime(p):
            continue
        even = (p+1) & -(p+1)
        odd = (p+1) // even
        children = frozenset(d for d in range(3, odd+1, 2) if odd % d == 0 and is_prime(d))
        if prod(children) != odd:
            continue
        b = even.bit_length() - 1
        for labels, free, paid, gain in states[:]:
            if paid+b <= 8 and children <= free:
                states.append((
                    labels | {p}, (free-children) | {p}, paid+b, gain * Fraction(p+1, p)
                ))
    cap = max(gain * Fraction(129, 128)**(8-paid) for _, _, paid, gain in states)
    assert len(states) == 31 and cap == Fraction(129, 65)
    assert cap < Fraction(512, 257) / (1 + Fraction(1, 257**2))
    print("a=8 prefix states", len(states), "gain cap", cap)


def odd_seed_allocations():
    _, maximum_core_span, _ = normalized_power(Q, MAX_CHARGE)
    tail = [NEUTRAL_TAIL]
    for j in range(PREFIX, PREFIX + maximum_core_span):
        p = charged_progression(j)
        tail.append(tail[-1] * Fraction(p+1, p-1))
    controls = NEUTRAL_CONTROLS + [
        (p, Fraction(p+1, p-1), 1) for p in map(charged_progression, range(PREFIX))
    ]
    ordinary_options = [
        (cc, bc/BINARY_THREE, cf, bf/BINARY_THREE, cz, bz)
        for cc, bc, cf, bf, cz, bz in assignments(controls)
    ]
    supplier_options = [
        (p, side, BINARY_THREE*floor, BINARY_THREE*cap)
        for p in (5,)
        for side in ("core", "binary")
        for floor, cap in path_bands(p, 5)
    ]

    survivors = {}
    for u in range(1, MAX_CHARGE + 1):
        R, D, Q_power = normalized_power(Q, u)
        assert R > 1 + Fraction(1, 2**24)
        binary_low = R / (1 + Fraction(1, 2**24))
        core_low = 2/R / (1 + Fraction(1, Q_power))
        core_high = 2/R
        for p, side, floor, cap in supplier_options:
            if (p, side) in survivors.get(u, set()):
                continue
            for cc, bc, cf, bf, cz, bz in ordinary_options:
                if cz > D or bz > u:
                    continue
                if side == "core":
                    cc, cf = cc*cap, cf*floor
                else:
                    bc, bf = bc*cap, bf*floor
                if cf >= core_high or bf >= R:
                    continue
                if not could_reach(cc, tail[D-cz], core_low):
                    continue
                if could_reach(bc, tail[u-bz], binary_low):
                    survivors.setdefault(u, set()).add((p, side))
                    break
    assert len(survivors) == 81
    print("odd seed valuation: excluded", [u for u in range(1, MAX_CHARGE+1) if u not in survivors])
    print("remaining supplier-and-packet options", {u: sorted(opts) for u, opts in survivors.items()})


if __name__ == "__main__":
    validate_small_supplier_claim()
    verify_a8()
    odd_seed_allocations()
