from fractions import Fraction
from itertools import product


CORES = (11, 17, 19, 23, 41, 53, 257)
MAX_CHARGE = 180
NEUTRAL_CONTROLS = [
    (7, Fraction(64, 51), 0),
    (31, Fraction(256, 243), 0),
    (127, Fraction(64, 63), 0),
]
NEUTRAL_TAIL = 1 / (1 - Fraction(8, 3 * (2**13 - 2)))
BINARY_NORMALIZATION = (1 + Fraction(1, 256)) * (1 + Fraction(1, 113))
BINARY_THREE = Fraction(4, 3)


def normalized_power(q, w):
    power = q**w
    dyadic_span = power.bit_length() - 1
    return Fraction(power, 2**dyadic_span), dyadic_span, power


def could_reach(factor, continuation, target):
    return (
        factor.numerator * continuation.numerator * target.denominator
        >= target.numerator * factor.denominator * continuation.denominator
    )


def assignments(controls):
    """Choose one of absent, core, or binary for each controlled label."""
    for choices in product(range(3), repeat=len(controls)):
        core_cap = core_floor = Fraction(1)
        binary_cap = binary_floor = BINARY_THREE
        core_cost = binary_cost = 0
        for (p, cap, cost), owner in zip(controls, choices):
            if owner == 1:
                core_cap *= cap
                core_floor *= Fraction(p+1, p)
                core_cost += cost
            elif owner == 2:
                binary_cap *= cap
                binary_floor *= Fraction(p+1, p)
                binary_cost += cost
        yield core_cap, binary_cap, core_floor, binary_floor, core_cost, binary_cost


def excluded_charges(q, prefix_length=4):
    p0 = 2*q - 1 if q % 3 == 1 else 4*q - 1
    step = 6*q
    early_charged = [p0 + step*j for j in range(prefix_length)]
    controls = NEUTRAL_CONTROLS + [
        (p, Fraction(p+1, p-1), 1) for p in early_charged
    ]
    options = tuple(assignments(controls))
    tail = [NEUTRAL_TAIL]
    _, max_core_span, _ = normalized_power(q, MAX_CHARGE)
    for j in range(prefix_length, prefix_length + max_core_span):
        p = p0 + step*j
        tail.append(tail[-1] * Fraction(p+1, p-1))
    excluded, near_one = [], []
    for w in range(1, MAX_CHARGE + 1):
        R, core_span, power = normalized_power(q, w)
        if R <= 1 + Fraction(1, 256):
            near_one.append(w)
            continue
        core_lower = 2/R / (1 + Fraction(1, power))
        binary_lower = R / BINARY_NORMALIZATION
        core_upper = 2/R
        for core_cap, binary_cap, core_floor, binary_floor, core_cost, binary_cost in options:
            if core_cost > core_span or binary_cost > w:
                continue
            if core_floor >= core_upper or binary_floor >= R:
                continue
            if not could_reach(core_cap, tail[core_span-core_cost], core_lower):
                continue
            if could_reach(binary_cap, tail[w-binary_cost], binary_lower):
                break
        else:
            excluded.append(w)
    return excluded, near_one


EXPECTED = {11: 73, 17: 80, 19: 74, 23: 105, 41: 179, 53: 179, 257: 178}

if __name__ == "__main__":
    results = {}
    for q in CORES:
        excluded, near_one = excluded_charges(q)
        assert len(excluded) == EXPECTED[q]
        print(q, "excluded", excluded, "near-one", near_one, flush=True)
        results[q] = excluded, near_one

    for q, w in [(41, 179), (53, 147), (257, 1), (257, 178)]:
        R, _, _ = normalized_power(q, w)
        assert 1 + Fraction(1, 2**12) < R < Fraction(4, 3)
    for q in (41, 53, 257):
        excluded, near_one = results[q]
        assert set(excluded) | set(near_one) == set(range(1, MAX_CHARGE + 1))
    assert 18 % 9 == 0
    assert (258 % 3 == 0 and 258 % 43 == 0 and 44 % 11 == 0 and 12 % 3 == 0)
    R, D, Q = normalized_power(53, 78)
    cap = Fraction(16, 15) * Fraction(64, 63) * NEUTRAL_TAIL
    sequential_caps = [cap]
    for j in range(D):
        p = 211 + 318*j
        sequential_caps.append(sequential_caps[-1] * Fraction(p+1, p-1))
    assert BINARY_THREE * sequential_caps[78] < R / ((1 + Fraction(1, 16)) * (1 + Fraction(1, 17)))
    assert sequential_caps[D] < 2/R / (1 + Fraction(1, Q))
    for q, order in [(41, 20), (53, 52), (257, 16)]:
        assert pow(2, order, q) == 1
        assert all(pow(2, j, q) != 1 for j in range(1, order))
    print("verified", sum(EXPECTED.values()), "allocation exclusions and four near-one cases")
