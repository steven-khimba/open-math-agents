"""Certify layer transfer prices in the fixed-167772161 branch."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path


SUPPLIERS = run_path(str(Path(__file__).with_name('erdos1052-high-transfer-suppliers.py')))
R, Z = SUPPLIERS['REPEATED']
CERTIFY_PRIMES = SUPPLIERS['certify_primes']
SMALL_SIMPLE = SUPPLIERS['SMALL_SIMPLE']
TERMINAL_CUTOFF = 30_000
PRIME_TEST_LIMIT = 10**10
MAX_TESTED_COPIES = 64
UNTIL_CHARGE = MAX_TESTED_COPIES + 1
LAYER_ERROR = Fraction(1, 2**2048)
EXPECTED = {
    15391: (17, (6, 18, 35, 52, 69, 86, 103, 120), 1722),
    15619: (23, (7, 12, 23, 58, 81, 104, 127, 150), 828),
    16651: (31, (7, 10, 35, 74, 119, 164, 215, 268), 272),
    17029: (43, (8, 18, 37, 80, 123, 168, 211, 267), 304),
    17839: (36, (14, 18, 52, 90, 129, 172, 216, 266), 311),
    18121: (23, (6, 14, 40, 75, 120, 165, 224, 277), 253),
}


def terminal_tail(w):
    support = (R, Z, w)
    candidates = []
    beyond_test_limit = Fraction(0)
    for i, j, h in product(range(7), repeat=3):
        odd = R**i * Z**j * w**h
        cost = 1 + j % 2
        while (value := (odd << cost) - 1) <= PRIME_TEST_LIMIT:
            if value not in support and (value >= 2224 or value in SMALL_SIMPLE):
                candidates.append(value)
            cost += 2
        beyond_test_limit += Fraction(8, 3 * (odd << cost))

    primes = CERTIFY_PRIMES(candidates)
    assert {3} | {p for p in primes if p <= TERMINAL_CUTOFF} == {3, 7, 31, 7933, 8191}
    full = prod(Fraction(q, q - 1) for q in support)
    inside_cube = prod(sum(Fraction(1, q**i) for i in range(7)) for q in support)
    finite_tail = sum(Fraction(2, p + 1) for p in primes if p > TERMINAL_CUTOFF)
    return finite_tail + beyond_test_limit + 2 * (full - inside_cube)


def small_groups(w):
    return ((3, 5, 19, 607, 19423), (7, 223), (7933,) if w == 15391 else (7933, 63463), (8191, 16381))


def mask_intervals(w, cap, error=LAYER_ERROR):
    groups = small_groups(w)
    intervals = []
    for mask in range(1 << len(groups)):
        selected = [group for index, group in enumerate(groups) if mask >> index & 1]
        known = prod(Fraction(p + 1, p) for group in selected for p in group)
        higher_paths = prod(Fraction(group[-1], group[-1] - 1) for group in selected)
        without_tail = (1 + error) * known * higher_paths
        intervals.append(((1 - error) * known, without_tail * cap, without_tail))
    return intervals


def screen_mantissas(w, cap):
    intervals = mask_intervals(w, cap)
    ordinary = [[] for _ in intervals]
    initial = [[] for _ in intervals]
    powers = [[q**e for e in range(UNTIL_CHARGE)] for q in (R, Z, w)]
    assert max(R, Z, w)**MAX_TESTED_COPIES * LAYER_ERROR < Fraction(1, 2)

    for copies in range(1, UNTIL_CHARGE):
        ordinary_need = [None] * len(intervals)
        initial_need = [None] * len(intervals)
        for i in range(copies + 1):
            for j in range(copies - i + 1):
                h = copies - i - j
                transfer = powers[0][i] * powers[1][j] * powers[2][h]
                dyadic = 1 << (transfer.bit_length() - 1)
                for mask, (lo, hi, without_tail) in enumerate(intervals):
                    if mask & 4 and i == 0:  # 7933+1 supplies one copy of 3967.
                        continue
                    if (transfer * lo.denominator < lo.numerator * dyadic
                            or transfer * hi.denominator > hi.numerator * dyadic):
                        continue
                    need = max(Fraction(1), Fraction(transfer, dyadic) / without_tail)
                    if ordinary_need[mask] is None or need < ordinary_need[mask]:
                        ordinary_need[mask] = need
                    if j and (initial_need[mask] is None or need < initial_need[mask]):
                        initial_need[mask] = need
        for profiles, needs in ((ordinary, ordinary_need), (initial, initial_need)):
            for profile, need in zip(profiles, needs, strict=True):
                if need is not None and (not profile or need < profile[-1][1]):
                    profile.append((copies, need))
    return ordinary, initial


def joint_layer_bounds(ordinary, initial, cap, max_layers, fallback=UNTIL_CHARGE):
    free = ordinary[0]
    cap_count = 0
    if free:
        cheapest_abundance = free[-1][1]
        assert cheapest_abundance > 1
        product_bound = cheapest_abundance
        while product_bound <= cap:
            product_bound *= cheapest_abundance
            cap_count += 1

    @cache
    def free_savings(remaining, start, capacity):
        best = 0
        if remaining:
            for index in range(start, len(free)):
                cost, abundance = free[index]
                if abundance <= capacity:
                    best = max(best, fallback - cost + free_savings(remaining - 1, index, capacity / abundance))
        return best

    @cache
    def ordinary_savings(remaining, used, first_mask, capacity):
        best = free_savings(min(remaining, cap_count), 0, capacity)
        if remaining:
            for mask in range(first_mask, len(ordinary)):
                if used & mask:
                    continue
                for cost, need in ordinary[mask]:
                    if need <= capacity:
                        best = max(best, fallback - cost + ordinary_savings(
                            remaining - 1, used | mask, mask + 1, capacity / need))
        return best

    def largest_saving(layers):
        # If the initial layer reaches the fallback cost, relax its group and tail requirements.
        best = ordinary_savings(layers - 1, 0, 1, cap)
        for mask, choices in enumerate(initial):
            for cost, need in choices:
                if need <= cap:
                    best = max(best, fallback - cost + ordinary_savings(layers - 1, mask, 1, cap / need))
        return best

    exact = tuple(fallback * layers - largest_saving(layers) for layers in range(1, max_layers + 1))
    # Saving layers use either one of at most four groups or one free-tail slot.
    defect = largest_saving(cap_count + 5)
    return exact, defect


def verify():
    for w, expected in EXPECTED.items():
        cap = 1 / (1 - terminal_tail(w))
        ordinary, initial = screen_mantissas(w, cap)
        bounds, defect = joint_layer_bounds(ordinary, initial, cap, max_layers=8)
        empty_price = ordinary[0][0][0] if ordinary[0] else UNTIL_CHARGE
        assert (empty_price, bounds, defect) == expected
        print(f'{w}: empty-layer price {empty_price}, eight bounds {bounds}, '
              f'slope-{UNTIL_CHARGE} defect {defect}', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
