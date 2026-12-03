"""Certify small ordinary supports at a=4*ell for the core 3^19."""

from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import floor, gcd, isqrt, prod
import sys

CORE = frozenset((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917, 17))
CHARGE = 12
CUTOFF = 10**14
LANE = Fraction(9034497, 8388608)
TARGET = LANE - Fraction(1, 2**14)
NESTED_NINE_DEFICIT = Fraction(1, 2**128)
NESTED_EIGHT_DEFICIT = Fraction(29, 2**131)
TOP_CHARGED_LEAF = 143556623544770914273611162510277214207
TOP_MERSENNE_LEAF = 2**127 - 1
NEUTRAL_CAPS = {
    1: Fraction(2),
    2: Fraction(13, 8),
    3: Fraction(5, 4),
    4: Fraction(29, 16),
}
UNARY_MULTIPLIERS = (2, 4, 6, 8, 12, 16, 18, 24, 32, 36, 48, 54, 64, 72)


@lru_cache(maxsize=None)
def survives_compositeness_tests(p):
    """False certifies composite. An extra probable prime only enlarges the cap."""
    if p < 3 or p % 2 == 0:
        return p == 2
    if p > 5 and (p % 3 == 0 or p % 5 == 0):
        return False
    odd_part = p - 1
    valuation = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        valuation += 1
    for base in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if base % p == 0:
            continue
        residue = pow(base, odd_part, p)
        if residue in (1, p - 1):
            continue
        for _ in range(valuation - 1):
            residue = residue * residue % p
            if residue == p - 1:
                break
        else:
            return False
    return True


@lru_cache(maxsize=None)
def path_cap(p, depth):
    coefficient = Fraction(3, 2) if p % 3 == 2 else NEUTRAL_CAPS[p % 5]
    cap = 1 + coefficient / (p - 1)
    if depth == 0:
        return cap

    # A mixed parent has an ordinary sibling of size at least 47.
    # This alternative also covers every omitted larger unary multiplier.
    parents = [1 + Fraction(2, 94 * p - 2)]
    for multiplier in UNARY_MULTIPLIERS:
        parent = multiplier * p - 1
        if parent not in CORE and survives_compositeness_tests(parent):
            parents.append(path_cap(parent, depth - 1))
    return min(cap, Fraction(p + 1, p) * max(parents))


def bounded_leaves(cutoff=CUTOFF):
    for charge in range(CHARGE + 1):
        for exponent in range(1, cutoff.bit_length() + 1):
            p = 2**exponent * 3**charge - 1
            if p > cutoff:
                break
            if p > 3 and p not in CORE and survives_compositeness_tests(p):
                yield p, charge


def gain_cap(excluded, depth, budget_limit=CHARGE):
    neutral = []
    best = [Fraction(1)] * (budget_limit + 1)
    for p, charge in bounded_leaves():
        if p in excluded:
            continue
        cap = path_cap(p, depth)
        if charge == 0:
            neutral.append(cap)
            continue
        # A downward update spends the candidate leaf at most once.
        for budget in range(budget_limit, charge - 1, -1):
            best[budget] = max(best[budget], best[budget - charge] * cap)

    high_path_sum = Fraction(2 * CHARGE + 4, CUTOFF - 1)
    return prod(neutral) * best[-1] / (1 - high_path_sum)





def trial_prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def check_small_odd_parts():
    certificates = {
        3: (241, 11),
        5: (61681, 30841, 7),
        7: (15790321, 5801, 967, 11),
        11: (353, 59, 5),
        13: (858001, 19, 5),
        19: (1217, 7),
        29: (59393, 19, 5),
        31: (290657, 251, 7),
    }

    for ell, path in certificates.items():
        assert pow(16, ell, path[0]) == path[0] - 1
        assert all(trial_prime(p) for p in path)
        assert all((p + 1) % child == 0 for p, child in zip(path, path[1:]))
        assert path[-1] in CORE
    assert pow(16, 17, 17**2) == 17**2 - 1

    # Pocklington: the displayed fully factored divisor exceeds sqrt(p).
    p = (16**23 + 1) // 17
    factors = ((2, 4, 11), (3, 1, 3), (5, 1, 3), (23, 1, 2),
               (89, 1, 3), (353, 1, 3), (397, 1, 3), (683, 1, 3), (2113, 1, 3))
    factored = prod(q**multiplicity for q, multiplicity, _ in factors)
    assert (p - 1) % factored == 0 and factored**2 > p
    for q, _, witness in factors:
        assert trial_prime(q) and pow(witness, p - 1, p) == 1
        assert gcd(pow(witness, (p - 1) // q, p) - 1, p) == 1
    assert (p + 1) % 11 == 0

    p = 13121
    assert trial_prime(p) and pow(16, 41, p) == p - 1
    assert p + 1 == 2 * 3**8
    assert Fraction(p + 1, p) * gain_cap({p}, 6, 4) < Fraction(1064, 1000) < TARGET
    print("Seed collisions: ell=3,5,7,11,13,17,19,23,29,31. Terminal charge cut: ell=41.")


def check_shallow_roots():
    def can_be_root(p):
        if p in CORE or p % 16 != 1 or not trial_prime(p):
            return False
        # A primitive seed prime has p = 1 mod 16*ell.
        period = (p - 1) // 16
        for d in range(1, isqrt(period) + 1):
            if period % d == 0:
                for ell in (d, period // d):
                    if ell >= 37 and ell != 41 and trial_prime(ell) and pow(16, ell, p) == p - 1:
                        return True
        return False

    for charge in range(CHARGE + 1):
        assert not can_be_root(2 * 3**charge - 1)
    for child_charge in range(CHARGE + 1):
        for exponent in (1, 2):
            child = 2**exponent * 3**child_charge - 1
            if child <= 3 or child in CORE or not trial_prime(child):
                continue
            for root_charge in range(CHARGE + 1 - child_charge):
                assert not can_be_root(2 * 3**root_charge * child - 1)
    print("No surviving root is a leaf or has a sole ordinary child that is a leaf.")


def four_leaf_menu():
    leaves = tuple(sorted(bounded_leaves()))
    assert leaves[0] == (47, 1)
    ranked = sorted((path_cap(p, 6) for p, _ in leaves), reverse=True)
    assert 1 + Fraction(2, CUTOFF) < ranked[2]
    best_three = prod(ranked[:3])
    assert best_three < Fraction(1072395, 1000000) < TARGET
    largest = floor(1 + 2 / (TARGET / best_three - 1))
    assert largest == 473
    menu = tuple(
        tuple(p for p, _ in group)
        for group in combinations([item for item in leaves if item[0] <= largest], 4)
        if sum(j for _, j in group) <= CHARGE
        and prod(path_cap(p, 6) for p, _ in group) >= TARGET
    )
    assert menu == ((47, 53, 71, 107), (47, 53, 71, 127), (47, 53, 71, 191))
    print("Four-leaf menu", menu)
    return menu, dict(leaves)


def projected_menu(leaf_count, lower, leaf_limits):
    options = tuple(sorted((p, j, path_cap(p, 6))
                           for p, j in bounded_leaves(leaf_limits[-1] - 1)))
    frontier = [()]
    counts = []
    for rank in range(1, leaf_count + 1):
        additions = []
        for prefix in frontier:
            previous = prefix[-1][0] if prefix else 0
            gain = prod(row[2] for row in prefix)
            remaining = CHARGE - sum(row[1] for row in prefix)
            for p, charge, cap in options:
                if p >= leaf_limits[rank - 1]:
                    break
                if p <= previous or charge > remaining:
                    continue
                later_cap = 1 + Fraction(2, p - 1)
                if gain * later_cap**(leaf_count + 1 - rank) < lower:
                    break
                if gain * cap * later_cap**(leaf_count - rank) >= lower:
                    additions.append(prefix + ((p, charge, cap),))
        frontier = additions
        counts.append(len(frontier))
    print("Projected leaf menu", counts, flush=True)
    return [(tuple(p for p, _, _ in prefix), sum(j for _, j, _ in prefix)) for prefix in frontier]


def possible_parents(active, forbidden, first, top, budget):
    choices = []
    # A parent using any new child below it would need at least this shift.
    first_parent = [min(top + 1, 2 * p * first - 1) for p in active]
    for size in range(1, len(active) + 1):
        for indices in combinations(range(len(active)), size):
            child_product = prod(active[i] for i in indices)
            for charge in range(budget + 1):
                factor = child_product * 3**charge
                if 2 * factor > top + 1:
                    break
                exponent = max(1, ((first + 1) // factor).bit_length() - 1)
                while (p := (factor << exponent) - 1) <= top:
                    if p >= first and p not in forbidden and survives_compositeness_tests(p):
                        choices.append((p, charge, indices))
                        for i in indices:
                            first_parent[i] = min(first_parent[i], p)
                    exponent += 1
    parent_cap = prod(1 + Fraction(2, p - 1) for p in first_parent)
    return sorted(choices), parent_cap


def check_window(leaves, initial_charge, bits, verbose=True):
    low = LANE - Fraction(1, 2**bits)
    nodes = 0
    forbidden = CORE.union(leaves)

    def visit(active, last, budget, gain):
        nonlocal nodes
        nodes += 1
        if gain >= LANE:
            return
        assert gain < low, (leaves, active, last, budget, gain)
        top = floor(1 + 2 * len(active) * LANE / (low - gain))
        first = max(last + 1, floor(gain / (LANE - gain)) + 1)
        if top < first:
            return
        choices, parent_cap = possible_parents(active, forbidden, first, top, budget)
        if gain * parent_cap < low:
            return
        for p, charge, indices in choices:
            new_active = tuple(sorted([q for i, q in enumerate(active) if i not in indices] + [p]))
            visit(new_active, p, budget - charge, gain * Fraction(p + 1, p))

    visit(leaves, 1, CHARGE - initial_charge, prod(Fraction(p + 1, p) for p in leaves))
    if verbose:
        print("Exhausted", leaves, nodes, "nodes, 0 window hits")
    return nodes


def check_seven_window(fixed, leaf_options, bits, node_cap):
    low = LANE - Fraction(1, 2**bits)
    nodes = 0
    forbidden = CORE.union(fixed)
    leaf_options = tuple((p, charge, path_cap(p, 6)) for p, charge in leaf_options)

    def visit(active, last, budget, gain, leaf, eligible):
        nonlocal nodes
        nodes += 1
        if nodes > node_cap:
            raise RuntimeError("Node cap reached")
        if gain >= LANE:
            return
        assert gain < low, (fixed, active, last, budget, gain, leaf)
        missing_leaf = leaf is None
        top = floor(1 + 2 * (len(active) + missing_leaf) * LANE / (low - gain))
        first = max(last + 1, floor(gain / (LANE - gain)) + 1)
        if top < first:
            return
        if missing_leaf:
            eligible = tuple(row for row in eligible if row[0] >= first and row[1] <= budget)
            if not eligible:
                return
        unavailable = forbidden if missing_leaf else forbidden.union((leaf,))
        choices, parent_cap = possible_parents(active, unavailable, first, top, budget)
        if missing_leaf:
            if gain * parent_cap * max(row[2] for row in eligible) < low:
                return
            for p, charge, _ in eligible:
                if p > top:
                    break
                updated = tuple(sorted(active + (p,)))
                visit(updated, p, budget - charge, gain * Fraction(p + 1, p), p, ())
        elif gain * parent_cap < low:
            return
        for p, charge, indices in choices:
            if missing_leaf and p >= eligible[-1][0]:
                break
            updated = tuple(sorted([q for i, q in enumerate(active) if i not in indices] + [p]))
            visit(updated, p, budget - charge, gain * Fraction(p + 1, p), leaf, eligible)

    initial_charge = sum(leaf_charge(p) for p in fixed)
    visit(fixed, 1, CHARGE - initial_charge, prod(Fraction(p + 1, p) for p in fixed), None, leaf_options)
    return nodes


def leaf_charge(p):
    value = p + 1
    charge = 0
    while value % 3 == 0:
        charge += 1
        value //= 3
    return charge


@lru_cache(maxsize=None)
def unary_charge_catalogue(p, depth):
    independent_cap = path_cap(p, 6)
    if depth == 0:
        return (independent_cap,) * (CHARGE + 1)
    best = [1 + Fraction(2, 94 * p - 2)] * (CHARGE + 1)
    for multiplier in UNARY_MULTIPLIERS:
        parent = multiplier * p - 1
        if parent in CORE or not survives_compositeness_tests(parent):
            continue
        charge = leaf_charge(parent)
        suffix = unary_charge_catalogue(parent, depth - 1)
        for budget in range(charge, CHARGE + 1):
            best[budget] = max(best[budget], suffix[budget - charge])
    return tuple(min(independent_cap, Fraction(p + 1, p) * cap) for cap in best)


def simultaneous_charge_cap(leaves, budget):
    best = [Fraction(1)] * (budget + 1)
    for p in leaves:
        choices = unary_charge_catalogue(p, 3)
        best = [max(best[remaining - spent] * choices[spent] for spent in range(remaining + 1))
                for remaining in range(budget + 1)]
    return best[-1]


def main():
    check_small_odd_parts()
    check_shallow_roots()
    exclusions = ({47, 53}, {47, 71}, {53, 71})
    assert all(gain_cap(exclusion, 6) < TARGET for exclusion in exclusions)
    print("Every leaf set contains at least two of 47, 53, 71.")
    menu, charges = four_leaf_menu()
    nodes = [check_window(leaves, sum(charges[p] for p in leaves), 41) for leaves in menu]
    print("Complete four-leaf window replay", sum(nodes), "nodes.")

    omitted = Fraction(3, 2) * CHARGE + Fraction(77, 30)
    scale = 2**45 - 1
    seed_error = LANE / 16**37
    assert seed_error + LANE * omitted / scale < Fraction(1, 2**14)
    assert all(sum(charges[p] for p in group) >= 6 for group in menu)
    omitted -= 9
    assert Fraction(1, 2**44) + LANE * omitted / scale < Fraction(1, 2**41)
    print("Surviving fifth leaf is below 2^45.")

    five = projected_menu(5, LANE - Fraction(1, 2**44), (2**45,) * 5)
    assert len(five) == 111
    counts = [check_window(leaves, charge, 51, verbose=False) for leaves, charge in five]
    print("Complete five-leaf window replay", sum(counts), "nodes.")
    scale = 2**55 - 1
    assert seed_error + LANE * (omitted + 9) / scale < Fraction(1, 2**44)
    assert min(charge for _, charge in five) >= 6
    assert seed_error + LANE * omitted / scale < Fraction(1, 2**51)
    assert Fraction(1, 2**54) + LANE * omitted / scale < Fraction(1, 2**51)
    print("Surviving sixth leaf is below 2^55.")


def six_leaf_stage(prefixes, start=0, stop=None):
    requested = {tuple(map(int, prefix.split(","))) for prefix in prefixes}
    six = projected_menu(6, LANE - Fraction(1, 2**54), (2**45,) * 5 + (2**55,))
    assert len(six) == 1145
    assert max(leaves[-1] for leaves, _ in six) == 4274901208793087
    assert min(charge for _, charge in six) >= 6
    scale = 2**67 - 1
    seed_error = LANE / 16**37
    assert seed_error + LANE * (18 + Fraction(77, 30)) / scale < Fraction(1, 2**54)
    assert seed_error + LANE * (9 + Fraction(77, 30)) / scale < Fraction(1, 2**63)
    assert seed_error + LANE * Fraction(3, 2) / (2**64 - 1) < Fraction(1, 2**63)
    assert seed_error + 2 * LANE / (2**65 - 1) < Fraction(1, 2**63)
    rows = sorted((leaves, charge) for leaves, charge in six if leaves[:4] in requested)
    assert rows and {leaves[:4] for leaves, _ in rows} == requested
    stop = len(rows) if stop is None else stop
    assert 0 <= start < stop <= len(rows)
    counts = [check_window(leaves, charge, 63) for leaves, charge in rows[start:stop]]
    print("Complete six-leaf shard", stop - start, "tuples", sum(counts), "nodes; range", start, stop)


def seven_leaf_groups(prefix, last_bits, charge_filter):
    fixed_prefix = tuple(map(int, prefix.split(",")))
    projection_bits = 66 if last_bits == 65 else 126
    lower = LANE - Fraction(1, 2**projection_bits)
    seven = projected_menu(7, lower, (2**45,) * 5 + (2**55, 2**last_bits))
    if last_bits == 130:
        assert len(seven) == 15807
    if last_bits == 65:
        assert len(seven) == 6817
        assert Fraction(1, 2**66) + LANE * Fraction(3, 2) / (2**64 - 1) < Fraction(1, 2**63)
        assert Fraction(1, 2**66) + 2 * LANE / (2**65 - 1) < Fraction(1, 2**63)
    if last_bits == 65 and charge_filter:
        seven = [(leaves, charge) for leaves, charge in seven
                 if (leaves[-1] < 2**64 or leaf_charge(leaves[-1]) == 0)
                 and simultaneous_charge_cap(leaves, CHARGE - charge) >= lower]
        assert Counter(leaves[:4] for leaves, _ in seven) == {
            (47, 53, 71, 107): 782, (47, 53, 71, 127): 2787,
            (47, 53, 71, 191): 1125, (47, 53, 71, 383): 108,
            (47, 53, 107, 127): 232,
        }
        assert min(charge for _, charge in seven) >= 6
        seed_error = LANE / 16**37
        assert seed_error + LANE * (18 + Fraction(77, 30)) / (2**130 - 1) < Fraction(1, 2**66)
        assert seed_error + LANE * (9 + Fraction(77, 30)) / (2**130 - 1) < Fraction(1, 2**126)
    wide_charge_filter = charge_filter and last_bits != 65
    options = defaultdict(list)
    for leaves, charge in seven:
        if leaves[:4] == fixed_prefix:
            if last_bits == 65 and leaves[-1] >= 2**64 and leaf_charge(leaves[-1]):
                continue
            if wide_charge_filter and simultaneous_charge_cap(leaves, CHARGE - charge) < lower:
                continue
            leaf = leaves[-1]
            options[leaves[:-1]].append((leaf, leaf_charge(leaf)))
    return sorted((leaves, sorted(choices)) for leaves, choices in options.items())


def seven_leaf_stage(prefix, start, stop, last_bits, node_cap=500000, charge_filter=False):
    groups = seven_leaf_groups(prefix, last_bits, charge_filter)
    stop = len(groups) if stop == 0 else stop
    assert 0 <= start < stop <= len(groups)
    nodes = tuples = capped = 0
    for index, (leaves, leaves_options) in enumerate(groups[start:stop], start):
        try:
            used = check_seven_window(leaves, leaves_options, 126, node_cap)
        except RuntimeError as error:
            print("Open", index, leaves, str(error), flush=True)
            capped += 1
            continue
        nodes += used
        tuples += len(leaves_options)
        print("Exhausted", index, leaves, len(leaves_options), "tuples", used, "nodes", flush=True)
    print("Seven-leaf shard", start, stop, tuples, "tuples", nodes, "nodes", capped, "capped", flush=True)


def seven_leaf_input(prefix, last_bits):
    with redirect_stdout(sys.stderr):
        groups = seven_leaf_groups(prefix, last_bits, True)
    for leaves, options in groups:
        fields = (item for p, charge in options for item in (p, charge, path_cap(p, 6)))
        print(len(leaves), *leaves, len(options), *fields)


def single_high_leaf():
    # Any forest in these windows contains at least two of these three leaves.
    exclusions = ({47, 53}, {47, 71}, {53, 71})
    assert all(gain_cap(exclusion, 6) < TARGET for exclusion in exclusions)
    assert min(sum(map(leaf_charge, pair)) for pair in exclusions) == 3
    assert (2**131 - 1) % 263 == 0
    labels = []
    for charge in range(10):
        first_exponent = 130 - (3**charge).bit_length()
        for exponent in range(first_exponent, first_exponent + 3):
            p = (3**charge << exponent) - 1
            if 2**129 <= p < 2**131 and survives_compositeness_tests(p):
                labels.append((p, charge))
    high = 2187 * 2**118 - 1
    assert labels == [(high, 7)]
    return high


def assert_nested_eighth_bound():
    assert NESTED_EIGHT_DEFICIT + 2 * LANE / (2**131 - 1) < Fraction(1, 2**126)
    assert not any(p >= 2**127 for p, _ in bounded_leaves(2**129 - 1))
    high = single_high_leaf()
    assert NESTED_EIGHT_DEFICIT + LANE * (1 - 1/path_cap(high, 6)) < Fraction(1, 2**14)
    assert gain_cap(set(), 6, 5) < Fraction(1_068_863, 1_000_000) < TARGET


def assert_nested_ninth_bound():
    deficit = NESTED_NINE_DEFICIT
    high = single_high_leaf()
    assert deficit + 2 * LANE / (2**129 - 1) < NESTED_EIGHT_DEFICIT < Fraction(1, 2**126)
    later_cap = 1 + Fraction(2, 2**131 - 1)
    for p8 in (TOP_CHARGED_LEAF, TOP_MERSENNE_LEAF):
        assert deficit + LANE * (1 - 1/(path_cap(p8, 6) * later_cap)) < Fraction(1, 2**126)
    assert leaf_charge(high) + leaf_charge(TOP_CHARGED_LEAF) + 3 > CHARGE
    pair_cap = path_cap(TOP_MERSENNE_LEAF, 6) * path_cap(high, 6)
    assert deficit + LANE * (1 - 1/pair_cap) < Fraction(1, 2**126)

    neutral = Fraction(77, 30)
    assert deficit + LANE * (18 + neutral) / (2**45 - 1) < Fraction(1, 2**14)
    assert deficit + LANE * (9 + neutral) / (2**45 - 1) < Fraction(1, 2**41)
    assert deficit + LANE * (18 + neutral) / (2**55 - 1) < Fraction(1, 2**44)
    assert deficit + LANE * (9 + neutral) / (2**55 - 1) < Fraction(1, 2**51)
    assert deficit + 6 * LANE / (2**66 - 1) < Fraction(1, 2**63)
    assert deficit + Fraction(3, 2) * LANE / (2**64 - 1) < Fraction(1, 2**63)
    assert deficit + 2 * LANE / (2**65 - 1) < Fraction(1, 2**63)

    # Conditional tenth-leaf cutoff once the nine-leaf replays are complete.
    actual_seed_error = LANE / 16**37
    assert actual_seed_error + LANE * (18 + neutral) / (2**127 - 1) < Fraction(1, 2**14)
    assert gain_cap(set(), 6, 5) < TARGET
    tenth_cutoff = 1 + LANE * (9 + neutral) / (deficit - actual_seed_error)
    assert 2**131 < tenth_cutoff < 2**132
    band = []
    for charge in range(7):
        first_exponent = 132 - (3**charge).bit_length()
        for exponent in range(first_exponent, first_exponent + 3):
            p = (3**charge << exponent) - 1
            if 2**131 <= p <= tenth_cutoff:
                band.append((charge, exponent))
                assert not survives_compositeness_tests(p)
    assert band == [(1, 130), (2, 128), (4, 125), (6, 122)]
    assert leaf_charge(high) > 6
    assert not any(p >= 2**127 for p, _ in bounded_leaves(2**129 - 1))


def eight_leaf_menu(seed_error=LANE / 16**37):
    low = LANE - Fraction(1, 2**126)
    assert seed_error + 4 * LANE / (2**66 - 1) < Fraction(1, 2**63)
    assert seed_error + Fraction(7, 2) * LANE / (2**65 - 1) < Fraction(1, 2**63)
    if seed_error == NESTED_EIGHT_DEFICIT:
        assert_nested_eighth_bound()
    elif seed_error + 2 * LANE / (2**128 - 1) >= Fraction(1, 2**126):
        assert seed_error + Fraction(3, 2) * LANE / (2**129 - 1) < Fraction(1, 2**126)
        assert seed_error + 2 * LANE / (2**130 - 1) < Fraction(1, 2**126)
        assert not any(p >= 2**127 for p, _ in bounded_leaves(2**129 - 1))
    elif seed_error + Fraction(3, 2) * LANE / (2**127 - 1) >= Fraction(1, 2**126):
        assert not any(p >= 2**127 for p, _ in bounded_leaves(2**128 - 1))
    assert (seed_error + Fraction(3, 2) * LANE / (2**64 - 1) + 2 * LANE / (2**67 - 1)
            < Fraction(1, 2**63))

    four = set(four_leaf_menu()[0])
    five = {leaves for leaves, _ in projected_menu(5, LANE - Fraction(1, 2**44), (2**45,) * 5)}
    six = {leaves for leaves, _ in projected_menu(6, LANE - Fraction(1, 2**54), (2**45,) * 5 + (2**55,))}
    seven_low = LANE - Fraction(1, 2**66)
    seven = {leaves for leaves, charge in projected_menu(7, seven_low, (2**45,) * 5 + (2**55, 2**65))
             if (leaves[-1] < 2**64 or leaf_charge(leaves[-1]) == 0)
             and simultaneous_charge_cap(leaves, CHARGE - charge) >= seven_low}
    windows = ((4, 14, four), (5, 44, five), (6, 54, six), (7, 66, seven))
    rows = projected_menu(8, low, (2**45,) * 5 + (2**55, 2**65, 2**127))
    assert len(rows) == 66276

    @lru_cache(maxsize=None)
    def path_log(p):
        coefficient = Fraction(3, 2) if leaf_charge(p) else NEUTRAL_CAPS[p % 5]
        return coefficient / (p - 1)

    @lru_cache(maxsize=None)
    def profile(prefix):
        if not prefix:
            return (Fraction(1),) * (CHARGE + 1)
        preceding = profile(prefix[:-1])
        current = unary_charge_catalogue(prefix[-1], 3)
        return tuple(max(preceding[budget - charge] * current[charge] for charge in range(budget + 1))
                     for budget in range(CHARGE + 1))

    survivors = []
    rejected = Counter()
    for leaves, charge in rows:
        if leaves[-1] >= 2**67 and leaves[-2] >= 2**64:
            rejected["conditional"] += 1
            continue
        for rank, bits, allowed in windows:
            if (leaves[:rank] not in allowed
                    and seed_error + LANE * sum(path_log(p) for p in leaves[rank:]) < Fraction(1, 2**bits)):
                rejected[rank] += 1
                break
        else:
            preceding = profile(leaves[:-1])
            current = unary_charge_catalogue(leaves[-1], 3)
            budget = CHARGE - charge
            if max(preceding[budget - j] * current[j] for j in range(budget + 1)) < low:
                rejected["charge"] += 1
            else:
                survivors.append((leaves, charge))
    assert rejected == {7: 6035, "charge": 12358}
    assert len(survivors) == 47883
    exceptions = [(leaves, charge) for leaves, charge in survivors if leaves[:-1] not in seven]
    assert exceptions == [((47, 53, 107, 127, 383, 1151, 6143, 8191), 11)]
    leaves, charge = exceptions[0]
    assert check_window(leaves, charge, 126) == 130
    survivors = [(leaves, charge) for leaves, charge in survivors if leaves[:-1] in seven]
    assert {leaves[:-1] for leaves, _ in survivors} == seven
    counts = Counter(leaves[:4] for leaves, _ in survivors)
    print("Eight-leaf projection", len(survivors), "tuples across", len(seven), "first-seven prefixes")
    print("Counts by first four", dict(sorted(counts.items())))
    return survivors


def eight_suffix_filter(rows, seed_error=LANE / 16**37):
    top_band = tuple(sorted(p for p, _ in bounded_leaves(2**127 - 1) if p >= 2**126))
    assert top_band == (143556623544770914273611162510277214207, 2**127 - 1)
    assert all(seed_error + LANE * (1 - 1 / path_cap(p, 6)) < Fraction(1, 2**126) for p in top_band)
    print("Final-leaf top band excluded independently", top_band)
    windows = ((7, 126), (6, 63), (5, 51), (4, 41))
    remaining = []
    rejected = Counter()
    for leaves, charge in rows:
        for rank, bits in windows:
            cap = simultaneous_charge_cap(leaves[rank:], CHARGE - charge)
            if seed_error + LANE * (1 - 1 / cap) < Fraction(1, 2**bits):
                rejected[rank] += 1
                break
        else:
            remaining.append((leaves, charge))
    assert rejected == {7: 5652, 6: 56, 5: 21, 4: 53}
    counts = Counter(leaves[:4] for leaves, _ in remaining)
    assert counts == {
        (47, 53, 71, 107): 5282, (47, 53, 71, 127): 25903,
        (47, 53, 71, 191): 8538, (47, 53, 71, 383): 511,
        (47, 53, 107, 127): 1866,
    }
    largest = max(leaves[-1] for leaves, _ in remaining)
    assert largest == 71778311772385457136805581255138607103 < 2**126
    print("Suffix window exclusions", dict(sorted(rejected.items())))
    print("Tighter eight-leaf projection", len(remaining), "tuples", dict(sorted(counts.items())))
    print("Largest admissible eighth leaf", largest)
    return remaining


def eight_leaf_input(prefixes, tight=False):
    requested = [tuple(map(int, prefix.split(","))) for prefix in prefixes]
    with redirect_stdout(sys.stderr):
        rows = eight_leaf_menu()
        if tight:
            rows = eight_suffix_filter(rows)
    grouped = defaultdict(list)
    for leaves, _ in rows:
        if any(leaves[:len(prefix)] == prefix for prefix in requested):
            leaf = leaves[-1]
            grouped[leaves[:-1]].append((leaf, leaf_charge(leaf), path_cap(leaf, 6)))
    assert grouped
    print("Eight-leaf continuation input", len(grouped), "groups", sum(map(len, grouped.values())), "tuples",
          file=sys.stderr)
    for leaves, options in sorted(grouped.items()):
        fields = (item for row in sorted(options) for item in row)
        print(len(leaves), *leaves, len(options), *fields)


def nine_leaf_projection(seed_error=LANE / 16**37, wider_deficit=Fraction(3, 2**128)):
    low = LANE - Fraction(1, 2**126)
    assert seed_error + 6 * LANE / (2**66 - 1) < Fraction(1, 2**63)
    assert not any(p >= 2**128 for p, _ in bounded_leaves(2**129 - 1))
    four = set(four_leaf_menu()[0])
    five = {leaves for leaves, _ in projected_menu(5, LANE - Fraction(1, 2**44), (2**45,) * 5)}
    six = {leaves for leaves, _ in projected_menu(6, LANE - Fraction(1, 2**54), (2**45,) * 5 + (2**55,))}
    seven_low = LANE - Fraction(1, 2**66)
    seven = {leaves for leaves, charge in projected_menu(7, seven_low, (2**45,) * 5 + (2**55, 2**65))
             if (leaves[-1] < 2**64 or leaf_charge(leaves[-1]) == 0)
             and simultaneous_charge_cap(leaves, CHARGE - charge) >= seven_low}
    typed = ((4, 14, four), (5, 44, five), (6, 54, six), (7, 66, seven))
    windows = ((8, 128), (7, 126), (6, 63), (5, 51), (4, 41))
    rows = projected_menu(9, low, (2**45,) * 5 + (2**55, 2**66, 2**128, 2**128))
    assert len(rows) == 296601

    @lru_cache(maxsize=24000)
    def profile(leaves):
        if not leaves:
            return (Fraction(1),) * (CHARGE + 1)
        preceding = profile(leaves[:-1])
        current = unary_charge_catalogue(leaves[-1], 3)
        return tuple(max(preceding[r - j] * current[j] for j in range(r + 1)) for r in range(CHARGE + 1))

    surviving = []
    rejected = Counter()
    for leaves, charged in rows:
        spare = CHARGE - charged
        earlier = profile(leaves[:-1])
        last = unary_charge_catalogue(leaves[-1], 3)
        if max(earlier[spare - j] * last[j] for j in range(spare + 1)) < low:
            rejected["charge"] += 1
            continue
        for rank, bits in windows:
            limit = Fraction(1, 2**bits)
            one_path = path_cap(leaves[rank], 6)
            if seed_error + LANE * (1 - 1 / one_path) >= limit:
                continue
            cap = profile(leaves[rank:])[spare]
            if seed_error + LANE * (1 - 1 / cap) < limit:
                rejected[rank] += 1
                break
        else:
            for rank, bits, allowed in typed:
                if leaves[:rank] in allowed:
                    continue
                cap = profile(leaves[rank:])[spare]
                if seed_error + LANE * (1 - 1 / cap) < Fraction(1, 2**bits):
                    rejected["typed", rank] += 1
                    break
            else:
                surviving.append((leaves, charged))
    assert rejected == {"charge": 85221, 6: 8364, 4: 130, 5: 39}
    assert len(surviving) == 202847
    print("Nine-leaf suffix and charge exclusions", dict(rejected))

    eight_deficit = Fraction(1, 2**128)
    settled_eight = set(eight_suffix_filter(eight_leaf_menu(eight_deficit), eight_deficit))
    extra_eight = set()
    for leaves, charged in eight_leaf_menu(wider_deficit):
        if (leaves, charged) in settled_eight:
            continue
        if all(wider_deficit + LANE * (1 - 1 / profile(leaves[rank:])[CHARGE - charged]) >= Fraction(1, 2**bits)
               for rank, bits in windows[1:]):
            extra_eight.add(leaves)
    top_charge = TOP_CHARGED_LEAF
    top_mersenne = TOP_MERSENNE_LEAF
    assert Counter(leaves[-1] for leaves in extra_eight) == {top_charge: 618, top_mersenne: 4991}
    assert all(seed_error + LANE * (1 - 1 / path_cap(p, 6)) < wider_deficit
               for p in (top_charge, top_mersenne))
    after_high = [(leaves, charged) for leaves, charged in surviving
                  if leaves[-1] < 2**126 or leaves[:-1] in extra_eight]
    assert len(after_high) == 157244
    top = {(leaves[:-2]) for leaves, _ in after_high if leaves[-1] >= 2**126}
    assert len(top) == sum(leaves[-1] >= 2**126 for leaves, _ in after_high) == 618
    assert all(leaves[-2:] == (top_charge, top_mersenne) for leaves, _ in after_high if leaves[-1] >= 2**126)
    assert leaf_charge(top_charge) == 3
    assert seed_error + LANE * (1 - 1 / (path_cap(top_charge, 6) * path_cap(top_mersenne, 6))) < Fraction(1, 2**125)
    print("High ninth-leaf classification", len(surviving) - len(after_high), "removed by wider eight envelope",
          len(top), "seven-leaf prefixes for the reserved-charge replay")

    after_top = [(leaves, charged) for leaves, charged in after_high if leaves[-1] < 2**126]
    small_class = [(leaves, charged) for leaves, charged in after_top if leaves[:4] == (47, 53, 71, 383)]
    assert len(small_class) == 1018 and len({leaves[:-1] for leaves, _ in small_class}) == 403
    remaining = [(leaves, charged) for leaves, charged in after_top if leaves[:4] != (47, 53, 71, 383)]
    counts = Counter(leaves[:4] for leaves, _ in remaining)
    assert counts == {(47, 53, 71, 127): 106128, (47, 53, 71, 191): 27724,
                      (47, 53, 71, 107): 15127, (47, 53, 107, 127): 6629}
    maxima = tuple(max(leaves[k] for leaves, _ in remaining) for k in range(9))
    print("Remaining exact-nine projection", sum(counts.values()), "tuples", dict(sorted(counts.items())))
    print("Maximum labels by rank", maxima)
    return after_top, sorted(top)


def nine_leaf_input(prefix, retained_seven=False, nested=False):
    with redirect_stdout(sys.stderr):
        if nested:
            assert_nested_ninth_bound()
            rows, retained = nine_leaf_projection(NESTED_NINE_DEFICIT, NESTED_EIGHT_DEFICIT)
        else:
            rows, retained = nine_leaf_projection()
    if retained_seven:
        for leaves in retained:
            print(len(leaves), *leaves, 0)
        return
    selection = tuple(map(int, prefix.split(",")))
    grouped = defaultdict(list)
    for leaves, _ in rows:
        if leaves[:len(selection)] == selection:
            final = leaves[-1]
            grouped[leaves[:-1]].append((final, leaf_charge(final), path_cap(final, 6)))
    assert grouped
    print("Nine-leaf continuation input", len(grouped), "groups", sum(map(len, grouped.values())), "tuples",
          file=sys.stderr)
    for leaves, options in sorted(grouped.items()):
        fields = (item for row in sorted(options) for item in row)
        print(len(leaves), *leaves, len(options), *fields)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--nine-menu"]:
        nine_leaf_projection()
    elif sys.argv[1:2] == ["--nine-top-input"]:
        nine_leaf_input("", retained_seven=True)
    elif sys.argv[1:2] == ["--nine-input"]:
        nine_leaf_input(sys.argv[2])
    elif sys.argv[1:2] == ["--nine-nested128"]:
        nine_leaf_input(sys.argv[2], nested=True)
    elif sys.argv[1:2] == ["--eight-envelope"]:
        deficit = Fraction(1, 2**128)
        envelope = eight_suffix_filter(eight_leaf_menu(deficit), deficit)
        assert min(charge for _, charge in envelope) >= 6
        seed_error = LANE / 16**37
        assert seed_error + LANE * (18 + Fraction(77, 30)) / (2**133 - 1) < deficit
        assert seed_error + LANE * Fraction(3, 2) / (2**129 - 1) < deficit
        assert seed_error + 2 * LANE / (2**130 - 1) < deficit
    elif sys.argv[1:2] in (["--eight-input"], ["--eight-tight-input"]):
        eight_leaf_input(sys.argv[2:], tight=sys.argv[1] == "--eight-tight-input")
    elif sys.argv[1:2] == ["--eight-tight-menu"]:
        eight_suffix_filter(eight_leaf_menu())
    elif sys.argv[1:2] == ["--eight-menu"]:
        eight_leaf_menu()
    elif sys.argv[1:2] in (["--seven"], ["--seven-charge"]):
        seven_leaf_stage(sys.argv[2], *map(int, sys.argv[3:]), charge_filter=sys.argv[1] == "--seven-charge")
    elif sys.argv[1:2] == ["--seven-input"]:
        seven_leaf_input(sys.argv[2], int(sys.argv[3]))
    elif sys.argv[1:2] == ["--range"]:
        six_leaf_stage(sys.argv[4:], int(sys.argv[2]), int(sys.argv[3]))
    elif len(sys.argv) > 1:
        six_leaf_stage(sys.argv[1:])
    else:
        main()
