"""Replay the six transfer budgets with first-prime bounds on upward paths."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path


REPEATED = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-repeat-layer-budget.py')))
BINARY = REPEATED['BINARY']
R, Z = BINARY['R'], BINARY['Z']
FORCED_PARENT = BINARY['SUPPLIERS']['FORCED_PARENT']
PARENT_FLOORS = {19423: 155383, 223: 1769281, 7933: 63463, 16381: 33548287}
# Given 63463 divides n in the six-candidate hypotheses, the pinned Lean proof
# gives an ordinary supplier at least this large. See the accompanying note.
LARGE_GROUP_TOP = 63_463
LARGE_PARENT_OF_63463 = 2_161_422_853


@cache
def parent_candidates(top, ceiling):
    limit = (ceiling + 1) // top
    assert top % 3 == 1
    multipliers = {multiplier * top - 1: multiplier for multiplier in range(2, limit + 1, 6)}
    candidates = BINARY['CERTIFY_PRIMES'](list(multipliers))
    least_factors = BINARY['SUPPLIERS']['smallest_factors'](max(limit, top + 1))
    return multipliers, candidates, least_factors


def possible_parents(top, ceiling, w, excluded=()):
    multipliers, candidates, least_factors = parent_candidates(top, ceiling)
    forced = {**FORCED_PARENT, 7933: top} if top == LARGE_GROUP_TOP else FORCED_PARENT
    repeated = {R, Z, w}

    def odd_factors(value):
        while value % 2 == 0:
            value //= 2
        while value > 1:
            prime = least_factors[value]
            exponent = 0
            while value % prime == 0:
                value //= prime
                exponent += 1
            yield prime, exponent

    def accepts_children(parent, factors, repeated, seen):
        for child, exponent in factors:
            if child in repeated:
                continue
            if exponent != 1 or child in seen or forced.get(child, parent) != parent:
                return False
            if child < 2224 and child not in BINARY['SMALL_SIMPLE']:
                return False
            if child % 3 == 2 and child != 5:
                return False
            seen.add(child)
            if not accepts_children(child, odd_factors(child + 1), repeated, seen):
                return False
        return True

    for parent in candidates:
        if parent in repeated or parent in excluded:
            continue
        if parent < 2224 and parent not in BINARY['SMALL_SIMPLE']:
            continue
        factors = [(top, 1), *odd_factors(multipliers[parent])]
        if accepts_children(parent, factors, repeated, {parent}):
            yield parent


def check_parent_floor(top, floor):
    for w in BINARY['EXPECTED']:
        allowed = list(possible_parents(top, floor, w))
        expected = [] if top == LARGE_GROUP_TOP and w != 17029 else [floor]
        assert allowed == expected, (w, top, allowed)


def path_cap(first):
    return Fraction(first + 1, first - 1)


def tightened_intervals(w, cap, error=BINARY['LAYER_ERROR']):
    groups = BINARY['small_groups'](w)
    floors = [LARGE_PARENT_OF_63463 if group[-1] == LARGE_GROUP_TOP else PARENT_FLOORS[group[-1]]
              for group in groups]
    path_bounds = [path_cap(floor) for floor in floors]
    intervals = []
    for mask in range(1 << len(groups)):
        selected = [index for index in range(len(groups)) if mask >> index & 1]
        known = prod(Fraction(p + 1, p) for index in selected for p in groups[index])
        above = prod(path_bounds[index] for index in selected)
        without_tail = (1 + error) * known * above
        intervals.append(((1 - error) * known, without_tail * cap, without_tail))
    return intervals


def check_orders(prime, factors, orders):
    assert prod(factors) == prime - 1
    assert BINARY['CERTIFY_PRIMES'](list(factors)) == factors
    for base, order in orders:
        assert (prime - 1) % order == 0 and pow(base, order, prime) == 1
        assert all(pow(base, order // factor, prime) != 1 for factor in factors if order % factor == 0)


def check_forced_primes():
    w = 17_029
    cutoff = 2_000_000
    possible_terminals = []
    for i, j, h in product(range(7), repeat=3):
        odd_part = R**i * Z**j * w**h
        cost = 1 + j % 2
        while (terminal := (odd_part << cost) - 1) <= cutoff:
            if terminal > BINARY['TERMINAL_CUTOFF'] and terminal not in {R, Z, w}:
                possible_terminals.append(terminal)
            cost += 2
    terminals = BINARY['CERTIFY_PRIMES'](sorted(possible_terminals))
    parent_floors = {
        34_057: (68_113, 544_903),
        126_943: (126_943, 16_248_703),
        131_071: (131_071, 4_194_271),
        524_287: (524_287, 1_048_573),
        544_927: (544_927, 243_037_441),
    }
    assert terminals == tuple(parent_floors)
    tail = BINARY['terminal_tail'](w)
    contributions = {}
    for terminal, (top, floor) in parent_floors.items():
        assert not list(possible_parents(top, floor - 1, w)), (terminal, top, floor)
        abundance = Fraction(terminal + 1, terminal)
        if top != terminal:
            # The w group has a certified simple parent with exactly this one child.
            assert terminal == 2*w - 1 and top == 2*terminal - 1
            abundance *= Fraction(top + 1, top)
        ceiling = abundance * path_cap(floor)
        old_contribution = Fraction(2, terminal + 1)
        new_contribution = 1 - 1 / ceiling
        assert 0 < new_contribution <= old_contribution
        contributions[terminal] = new_contribution
        tail += new_contribution - old_contribution

    small_parent = 155_383
    next_floor = 8_662_657
    assert small_parent + 1 == 8 * 19_423
    assert not list(possible_parents(19_423, next_floor - 1, w, excluded=(small_parent,)))
    groups = BINARY['small_groups'](w)
    known = prod(Fraction(p + 1, p) for group in groups for p in group) * Fraction(32, 31)
    path_floors = (next_floor, PARENT_FLOORS[223], LARGE_PARENT_OF_63463, PARENT_FLOORS[16381])
    assert tuple(group[-1] for group in groups) == (19423, 223, LARGE_GROUP_TOP, 16381)
    upper = known * prod(map(path_cap, path_floors)) / (1 - tail)
    assert upper < Fraction(1_999_997_056, 10**9) < Fraction(2) - Fraction(1, 2**798)
    print(f'{w}: absence of {small_parent} gives simple-abundance upper bound {float(upper):.10f} (rounded)', flush=True)

    parent_of_155383 = 1_108_813_087
    assert not list(possible_parents(small_parent, parent_of_155383 - 1, w))
    check_orders(small_parent, (2, 3, 19, 29, 47), ((2, 77691), (R, 155382), (Z, 155382), (w, 155382)))
    refined_group_cap = Fraction(small_parent + 1, small_parent) * path_cap(parent_of_155383)
    other_group_caps = prod(map(path_cap, path_floors[1:]))
    for terminal in (126_943, 131_071):
        upper = known * refined_group_cap * other_group_caps / (1 - tail + contributions[terminal])
        assert upper < Fraction(1_999_994, 10**6) < Fraction(2) - Fraction(1, 2**798)
        print(f'{w}: absence of {terminal} gives simple-abundance upper bound {float(upper):.10f} (rounded)', flush=True)
    assert 126_943 + 1 == 32 * R and 131_071 + 1 == 2**17
    check_orders(126_943, (2, 3, 21157), ((2, 63471), (R, 63471), (Z, 42314), (w, 63471)))
    check_orders(131_071, (2, 3, 5, 17, 257), ((2, 17), (R, 1285), (Z, 3855), (w, 13107)))



def verify():
    for top, floor in PARENT_FLOORS.items():
        check_parent_floor(top, floor)
    check_parent_floor(LARGE_GROUP_TOP, LARGE_PARENT_OF_63463)
    check_forced_primes()

    # These are fresh module namespaces from run_path. Reuse the two enumerators
    # unchanged, with the tighter interval constructor only in this replay.
    BINARY['screen_mantissas'].__globals__['mask_intervals'] = tightened_intervals
    REPEATED['repeated_profiles'].__globals__['BINARY']['mask_intervals'] = tightened_intervals

    assert 4 * REPEATED['ODD_ERROR'].denominator < R**67
    assert 4 * BINARY['LAYER_ERROR'].denominator < min(Z**128, min(REPEATED['PREVIOUS'])**512)
    ratio = Fraction(R + 1, R)
    odd_error, even_error = REPEATED['ODD_ERROR'], BINARY['LAYER_ERROR']
    profiles = REPEATED['repeated_profiles']
    for w in BINARY['EXPECTED']:
        cap = 1 / (1 - BINARY['terminal_tail'](w))
        ordinary, initial = BINARY['screen_mantissas'](w, cap)
        bounds, defect = BINARY['joint_layer_bounds'](ordinary, initial, cap, max_layers=8)
        repeated = (
            profiles(w, R, ratio, odd_error, cap),
            profiles(w, R, 1 / ratio, odd_error, cap),
            profiles(w, R, Fraction(1), odd_error, cap),
            profiles(w, Z, Fraction(1), even_error, cap),
            profiles(w, w, Fraction(1), even_error, cap),
        )
        scenarios = REPEATED['joint_scenarios'](w, cap, repeated, (ordinary, initial))
        _, old_bounds, old_defect = BINARY['EXPECTED'][w]
        assert all(new >= old for new, old in zip(bounds, old_bounds, strict=True))
        assert defect <= old_defect
        assert all(new >= old for new, old in zip(scenarios, REPEATED['EXPECTED'][w][2], strict=True))
        print(f'{w}: binary {bounds}, defect {defect}; repeated scenarios {scenarios}', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
