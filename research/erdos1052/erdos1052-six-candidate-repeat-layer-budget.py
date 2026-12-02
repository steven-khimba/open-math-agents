"""Bound outside inputs across the repeated-source cyclotomic layers."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
BINARY = run_path(str(DIRECTORY / 'erdos1052-six-candidate-layer-budget.py'))
R, Z = BINARY['R'], BINARY['Z']
OUTSIDE_CUTS = run_path(str(DIRECTORY / 'erdos1052-six-candidate-joint-cuts.py'))['EXPECTED']
PREVIOUS = {
    15391: (26, 75, 20),
    15619: (18, 71, 28),
    16651: (20, 85, 31),
    17029: (13, 85, 19),
    17839: (19, 64, 40),
    18121: (24, 85, 23),
}
LIMIT = 32
FALLBACK = LIMIT + 1
ODD_ERROR = Fraction(1, 2**768)
EXPECTED = {
    15391: ((33, 33, 33, 10, 32), 473, (75, 75, 75, 94, 84, 139)),
    15619: ((33, 33, 33, 27, 17), 119, (71, 71, 82, 115, 80, 146)),
    16651: ((33, 29, 33, 24, 31), 105, (85, 88, 85, 99, 85, 138)),
    17029: ((33, 12, 33, 19, 27), 204, (85, 85, 85, 85, 85, 118)),
    17839: ((33, 33, 33, 16, 25), 280, (64, 90, 76, 108, 85, 148)),
    18121: ((33, 33, 33, 22, 26), 92, (85, 89, 85, 103, 98, 160)),
}


def repeated_profiles(w, source, normalization, error, cap):
    groups = BINARY['small_groups'](w)
    costs = [sum(((p + 1) & -(p + 1)).bit_length() - 1
                 for bit, group in enumerate(groups) if mask >> bit & 1 for p in group)
             for mask in range(1 << len(groups))]
    intervals = BINARY['mask_intervals'](w, cap, error)
    cross = tuple(q for q in (R, Z, w) if q != source)
    profiles = [[] for _ in intervals]

    for deficit in range(1, LIMIT + 1):
        below = source**deficit * normalization
        denominator = below.numerator
        assert 2 * denominator * error < 1
        odd_limit = 2 * denominator // below.denominator
        needs = [None] * len(intervals)
        first = 1
        while first <= odd_limit:
            second = 1
            while first * second <= odd_limit:
                numerator = first * second * below.denominator
                cost = max(0, denominator.bit_length() - numerator.bit_length())
                scaled = numerator << cost
                if scaled < denominator:
                    cost += 1
                    scaled <<= 1
                while scaled <= 2 * denominator:
                    for mask, (lo, hi, without_tail) in enumerate(intervals):
                        if cost < costs[mask] or (mask & 4 and source != R and first == 1):
                            continue
                        if (scaled * lo.denominator < lo.numerator * denominator
                                or scaled * hi.denominator > hi.numerator * denominator):
                            continue
                        need = max(Fraction(1), Fraction(scaled, denominator) / without_tail)
                        if needs[mask] is None or need < needs[mask]:
                            needs[mask] = need
                    cost += 1
                    scaled <<= 1
                second *= cross[1]
            first *= cross[0]
        for profile, need in zip(profiles, needs, strict=True):
            if need is not None and (not profile or need < profile[-1][1]):
                profile.append((deficit, need))
    return profiles


def pareto(options):
    best_for_cost = {}
    for cost, need in options:
        best_for_cost[cost] = min(best_for_cost.get(cost, need), need)
    frontier = []
    for cost, need in sorted(best_for_cost.items()):
        if not frontier or need < frontier[-1][1]:
            frontier.append((cost, need))
    return frontier


def merge(states, other_states, cap):
    combined = {}
    for mask, options in states.items():
        for other_mask, other_options in other_states.items():
            if mask & other_mask:
                continue
            union = mask | other_mask
            for cost, need in options:
                for other_cost, other_need in other_options:
                    total_need = need * other_need
                    if total_need <= cap:
                        combined.setdefault(union, []).append((cost + other_cost, total_need))
    return {mask: pareto(options) for mask, options in combined.items()}


def impose_floor(states, floor):
    return {mask: pareto((max(floor, cost), need) for cost, need in options) for mask, options in states.items()}


def layers(profiles, cap, fallback, fixed_cost=0):
    states = {0: [(fixed_cost, Fraction(1))]}
    for profile in profiles:
        choices = {mask: options for mask, options in enumerate(profile) if options}
        # A layer above the enumeration threshold can consume no groups in this relaxation.
        choices[0] = [*profile[0], (fallback, Fraction(1))]
        states = merge(states, choices, cap)
    return states


def joint_scenarios(w, cap, repeated, binary):
    positive, negative, nonsquarefree, at_z, at_w = repeated
    at_two, seed = binary
    min_r, min_total, min_indirect = PREVIOUS[w]
    min_z, min_w, min_pair = OUTSIDE_CUTS[w]
    scenarios = (
        (1, (negative,), 1, 1),
        (4, (negative,), 1, 1),
        (1, (negative, nonsquarefree), 1, 1),
        (1, (negative, negative, positive), 1, 1),
        (1, (negative,), 2, 2),
        (2, (negative, negative, positive), 2, 2),
    )
    results = []
    for binary_count, r_profiles, z_count, w_count in scenarios:
        r_rows = impose_floor(layers(r_profiles, cap, FALLBACK, fixed_cost=1), min_r)
        z_rows = impose_floor(layers([at_z] * z_count, cap, FALLBACK), min_z)
        w_rows = impose_floor(layers([at_w] * w_count, cap, FALLBACK), min_w)
        repeated_rows = merge(r_rows, impose_floor(merge(z_rows, w_rows, cap), min_pair), cap)
        seed_rows = impose_floor(layers([seed] + [at_two] * (binary_count - 1), cap, BINARY['UNTIL_CHARGE']),
                                 min_indirect + 1)
        best = min(max(outside, seeded, min_total)
                   for r_mask, combined in repeated_rows.items() for b_mask, at_binary in seed_rows.items()
                   if not r_mask & b_mask
                   for outside, r_need in combined for seeded, b_need in at_binary if r_need * b_need <= cap)
        results.append(best)
    return tuple(results)


def verify():
    assert 4 * ODD_ERROR.denominator < R**67
    assert 4 * BINARY['LAYER_ERROR'].denominator < min(Z**128, min(PREVIOUS)**512)
    for w in PREVIOUS:
        cap = 1 / (1 - BINARY['terminal_tail'](w))
        ratio = Fraction(R + 1, R)
        repeated = (
            repeated_profiles(w, R, ratio, ODD_ERROR, cap),
            repeated_profiles(w, R, 1 / ratio, ODD_ERROR, cap),
            repeated_profiles(w, R, Fraction(1), ODD_ERROR, cap),
            repeated_profiles(w, Z, Fraction(1), BINARY['LAYER_ERROR'], cap),
            repeated_profiles(w, w, Fraction(1), BINARY['LAYER_ERROR'], cap),
        )
        plain = tuple(profile[0][0][0] if profile[0] else FALLBACK for profile in repeated)
        merged = [pareto(option for profile in repeated for option in profile[mask]) for mask in range(16)]
        _, defect = BINARY['joint_layer_bounds'](merged, merged, cap, max_layers=1, fallback=FALLBACK)
        scenarios = joint_scenarios(w, cap, repeated, BINARY['screen_mantissas'](w, cap))
        assert (plain, defect, scenarios) == EXPECTED[w]
        print(f'{w}: layers without groups {plain}; universal defect {defect}; joint scenarios {scenarios}',
              flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
