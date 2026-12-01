"""Check binary transfers in the three sole-257 prefixes of PR 97724."""

from fractions import Fraction
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import ceil, floor, isqrt, prod
from pathlib import Path


R = 257
TRANSFER_LIMIT = 3500
LAYER_LIMIT = 5341
HIGH_LAYER_LIMIT = 40000
WINDOW_SCALE = 2**96
COMPLEMENT_CASES = {
    (5056, 391), (4840, 186), (4840, 391), (4840, 1778), (4840, 2098), (4840, 3192),
    (3528, 364), (3528, 1253), (3528, 1600), (3528, 1778), (3528, 2667),
    (3528, 2809), (3528, 3334), (3528, 3422),
}
COLLISION_ALLOCATIONS = {
    (5056, 5342), (4840, 5342), (4840, 6756), (4840, 8348), (4840, 9735),
    (4840, 13113), (4840, 13504), (4840, 15859), (4840, 18269), (4840, 22038),
    (4840, 35211), (4840, 38012), (4840, 38980), (4840, 39604),
    (3528, 6756), (3528, 7965), (3528, 8578), (3528, 16499), (3528, 20082), (3528, 20099),
    (3528, 21291), (3528, 23824), (3528, 27424), (3528, 30394), (3528, 31603),
    (3528, 33772), (3528, 34981), (3528, 35594), (3528, 36759), (3528, 38581),
}
PREFIXES = (
    (5056, ({3, 5, 19, 607}, {7, 223}, {31, 3967}), 223, 1127710),
    (4840, ({3, 5, 19, 607}, {7, 223}, {4111}, {31}), 223, 1079542),
    (3528, ({3, 5, 19}, {7, 223, 1783}, {31, 991}), 1783, 228223),
)


def load_filter():
    path = Path(__file__).with_name("erdos1052-pure-forest-gap.py")
    spec = spec_from_file_location("forest_gap", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.could_be_prime


could_be_prime = load_filter()


def twos(n):
    return (n & -n).bit_length() - 1


def simple_abundance(primes):
    return prod(Fraction(p + 1, p) for p in primes)


def low_partitions(cutoff, groups, child, supplier_minimum, limit, slack=1, extra_selected_cost=0, start=1):
    slack = Fraction(ceil(Fraction(slack) * WINDOW_SCALE), WINDOW_SCALE)
    support = set().union(*groups)
    # Each listed tree is linked through simple successors. No edge crosses trees.
    for group in groups:
        reached = {min(group)}
        while True:
            expanded = reached | {
                q for q in group
                if any((q + 1) % p == 0 or (p + 1) % q == 0 for p in reached)
            }
            if expanded == reached:
                break
            reached = expanded
        assert reached == group
        assert all((p + 1) % q for p in group for q in support - group)

    allocations = []
    for flags in product((False, True), repeat=len(groups)):
        repeated_side = set().union(*(group for flag, group in zip(flags, groups) if flag))
        on_repeated_side = child in repeated_side
        spent = 1 + sum(twos(p + 1) for p in repeated_side) + on_repeated_side
        special = Fraction(supplier_minimum + 1, supplier_minimum) if on_repeated_side else 1
        allocations.append((
            tuple(sorted(repeated_side)),
            simple_abundance(repeated_side),
            simple_abundance(support - repeated_side),
            spent, special,
        ))

    survivors = []
    transfer = R**(start - 1)
    for u in range(start, limit + 1):
        transfer *= R
        width = transfer.bit_length()
        selected_num = slack.numerator << width
        selected_den = transfer * slack.denominator
        binary_num = transfer * slack.numerator
        binary_den = slack.denominator << (width - 1)
        selected_cost = width + extra_selected_cost
        for repeated_side, repeated_low, binary_low, spent, special in allocations:
            if spent > selected_cost:
                continue
            if repeated_low.numerator * selected_den >= repeated_low.denominator * selected_num:
                continue
            if binary_low.numerator * binary_den >= binary_low.denominator * binary_num:
                continue
            remaining_cost = selected_cost - spent
            # Bernoulli gives (1 + 1/cutoff)**remaining_cost >= 2 here.
            if remaining_cost >= cutoff:
                survivors.append((u, repeated_side))
                continue
            tail = special * Fraction(cutoff + 1, cutoff)**remaining_cost
            if repeated_low * Fraction(R*R + 1, R*R) * tail >= Fraction(2**width, transfer):
                survivors.append((u, repeated_side))
    return survivors


def exclude_exceptional_partition():
    u = 44
    transfer = R**u
    target = Fraction(transfer, 2**(transfer.bit_length() - 1))
    lower = target * Fraction(2**32, 2**32 + 1)
    abundance = simple_abundance((7, 31, 223, 991, 1783))
    assert abundance * Fraction(4112, 4111) > target
    stack = [(3528, abundance, (991, 1783), u - 1)]
    visited = greatest_horizon = 0
    while stack:
        last, abundance, roots, remaining = stack.pop()
        assert abundance < lower
        tail_cost = 2 * len(roots) + 8 + 2 * remaining
        horizon = int(tail_cost / (1 - abundance / lower)) + 1
        assert horizon <= 20_000_000
        visited += 1
        greatest_horizon = max(greatest_horizon, horizon)
        for size in range(len(roots) + 1):
            for children in combinations(roots, size):
                first = max(last, 228222) if 1783 in children else last
                odd_part = prod(children)
                for charge in range(remaining + 1):
                    if 2 * odd_part > horizon + 1:
                        break
                    shift = max(1, ((first + 1) // odd_part).bit_length())
                    successor = odd_part << shift
                    while successor <= horizon + 1:
                        q = successor - 1
                        successor *= 2
                        if q % 3 != 1 or q == 4111 or not could_be_prime(q):
                            continue
                        weight = abundance * Fraction(q + 1, q)
                        if weight < target:
                            updated = tuple(r for r in roots if r not in children) + (q,)
                            stack.append((q, weight, updated, remaining - charge))
                    odd_part *= R
    return visited, greatest_horizon


def connected_trees(support):
    pending = set(support)
    groups = []
    while pending:
        group = {min(pending)}
        pending -= group
        while True:
            neighbours = {
                q for q in pending
                if any((q + 1) % p == 0 or (p + 1) % q == 0 for p in group)
            }
            if not neighbours:
                break
            group |= neighbours
            pending -= neighbours
        groups.append(group)
    return groups


def load_sole_branch():
    path = Path(__file__).with_name("erdos1052-sole-repeat-list.py")
    spec = spec_from_file_location("sole_repeat", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reconstruct_low_prefixes():
    sole = load_sole_branch()
    pure = sole.load_helper("large-repeat-pure-forest")
    pure.CUTOFF = sole.CUTOFF
    factors = pure.least_factors()
    primes = [p for p in range(3, sole.CUTOFF + 1, 2) if factors[p] == p]
    terminal, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    fermat_phases = {5: 1, 17: 2, 257: 3, 641: 5}
    phase_states = set(
        sole.initial_states(R, pure, terminal, fermat_phases, primes, minimum_e=1024)
    )
    weights = {state[1] for state in phase_states}
    reconstructed = set()
    supports = set()
    trees, terminals = pure.pure_trees(R)
    for _, weight, primes_in_prefix, _ in pure.forests(trees, (1 << len(terminals)) - 1):
        if weight not in weights:
            continue
        roots = tuple(sorted(q for q in primes_in_prefix if not any(
            p > q and (p + 1) % q == 0 for p in primes_in_prefix
        )))
        state = (sole.CUTOFF, weight, roots, sole.visible_width(primes_in_prefix), 3)
        if state in phase_states:
            reconstructed.add(state)
            supports.add(tuple(sorted(primes_in_prefix)))
    assert len(supports) == len(phase_states) == 13 and reconstructed == phase_states
    assert all(5 in prefix for prefix in supports)
    return sorted(supports), terminal, next_vertices


def exclude_forest_allocation(cutoff, primes, target, lower, terminal_tail, next_vertices):
    """Exclude all simple forest completions of an origin allocation."""
    # Widen the interval before the exact search to keep its fractions small.
    target = Fraction(ceil(target * WINDOW_SCALE), WINDOW_SCALE)
    lower = Fraction(floor(lower * WINDOW_SCALE), WINDOW_SCALE)
    roots = tuple(sorted(q for q in primes if not any(
        p > q and (p + 1) % q == 0 for p in primes
    )))
    stack = [(cutoff, simple_abundance(primes), roots)]
    visited = greatest_horizon = 0
    while stack:
        last, abundance, roots = stack.pop()
        visited += 1
        assert abundance < lower
        deficit = 1 - abundance / lower
        if Fraction(2 * len(roots), last) + terminal_tail(last, True) < deficit:
            continue
        horizon = 2 * last
        while Fraction(2 * len(roots), horizon) + terminal_tail(horizon, True) >= deficit:
            horizon *= 2
            assert horizon < 2**66
        greatest_horizon = max(greatest_horizon, horizon)
        for p, children, _ in next_vertices(roots, last, horizon, True):
            weight = abundance * Fraction(p + 1, p)
            if weight < target:
                new_roots = tuple(q for q in roots if q not in children) + (p,)
                stack.append((p, weight, new_roots))
    return visited, greatest_horizon


def transfer_targets(u):
    transfer = R**u
    binary = Fraction(transfer, 2**(transfer.bit_length() - 1))
    return binary, 2 / binary


def verify_full_low_screen():
    supports, terminal_tail, next_vertices = reconstruct_low_prefixes()
    found = []
    visited = greatest_horizon = 0
    for prefix in supports:
        limit = 177 if 13 in prefix else 12
        for u, repeated_side in low_partitions(2000, connected_trees(prefix), None, 1, limit):
            binary_primes = set(prefix) - set(repeated_side)
            found.append((u, tuple(sorted(binary_primes))))
            target, _ = transfer_targets(u)
            lower = target * Fraction(2**24, 2**24 + 1)
            states, bound = exclude_forest_allocation(
                2000, binary_primes, target, lower, terminal_tail, next_vertices
            )
            visited += states
            greatest_horizon = max(greatest_horizon, bound)
    assert sorted(found) == [(9, (31, 991)), (54, (7, 13, 1663)), (124, (3, 5, 79))]
    assert R**13 > 2**32 + 1
    for exponent, prime in ((56, 5153), (296, 80513), (536, 4289)):
        assert all(prime % d for d in range(2, isqrt(prime) + 1))
        assert prime % 3 == 2 and pow(2, exponent, prime) == prime - 1
    print(f"Full low screen: {visited} binary states, greatest horizon {greatest_horizon}.")


def verify_higher_exponent_exclusions():
    seed = load_sole_branch().load_helper("three-v11-seed")
    seed.LUCAS.update({
        79164837199873: (5, {2: 43, 3: 2}),
        39582418599937: (5, {2: 42, 3: 2}),
        474989023199233: (5, {2: 44, 3: 3}),
        342625415401046017: (5, {2: 46, 3: 2, 541: 1}),
        31525197391593473: (3, {2: 52, 7: 1}),
        235541: (2, {2: 2, 5: 1, 11777: 1}),
        11923211009: (3, {2: 8, 4337: 1, 10739: 1}),
    })
    path = (79164837199873, 39582418599937, 163, 41)
    assert pow(R, 2**42, path[0]) == path[0] - 1
    assert all(seed.certified_prime(p) and p not in (5, R) for p in path)
    assert all((p + 1) % child == 0 for p, child in zip(path, path[1:]))
    assert path[-1] % 3 == 2
    for valuation, prime, children in (
        (43, 474989023199233, (101, 317)),
        (45, 342625415401046017, (235541, 11923211009)),
        (48, 31525197391593473, ()),
    ):
        assert prime != R and seed.certified_prime(prime)
        assert pow(R, 2**valuation, prime) == prime - 1
        for q in children or (prime,):
            assert q not in (5, R) and q % 3 == 2 and seed.certified_prime(q)
            if children:
                assert (prime + 1) % q == 0
    print("Also excluded v_2(e) = 42, 43, 45 and 48.")


def verify_layer_rounding(transfers):
    """Check the rational comparisons used in the exact layer bounds."""
    f = Fraction(R, R - 1)
    remainder = 1 + Fraction(1, 2**24)
    assert f**177 < 2
    for k, threshold in enumerate((178, 356, 534, 712, 889), 1):
        assert f**(threshold - 1) * remainder < 2**k < f**threshold / remainder
    for u in transfers:
        units = (R**u).bit_length() - 1 - 8 * u
        assert 0 <= u - 1 - 177 * units < 176
    assert pow(2, 24, 97) == 96 and 98 % 7**2 == 0
    assert (2**9 - 1) % 7 == 0
    assert Fraction(1, 257) - Fraction(1, 256**3) > Fraction(4, 3 * 511)
    x = 256
    assert Fraction(x, x + 1) - Fraction(1, x**2) > Fraction(99, 100)
    assert Fraction(4 * x, 3 * (4 * x - 1)) < Fraction(334, 1000)
    assert Fraction(x, 2 * x - 1) < Fraction(502, 1000)
    assert Fraction(2 * x, 8 * (2 * x - 1) - 2) < Fraction(126, 1000)
    assert (R**186).bit_length() - 1 - 8 * 186 == 1
    assert 186 - 1 - 176 < 2**4 - 1
    assert (R**889).bit_length() - 1 - 8 * 889 == 5
    print("Verified the exact layer thresholds and the u=889 concentration comparison.")


def verify_pure_layer_screen():
    """Exclude the required prime pair for odd reduced indices below 1,000."""
    for b in range(5, 1000, 6):
        exponent = 8 * b + 1
        if any(exponent % d == 0 for d in range(3, isqrt(exponent) + 1, 2)):
            continue
        if any(pow(2, exponent, d) == 1 or pow(2, exponent + 1, d) == 3
               for d in range(5, 200001, 2)):
            continue
        terminal = 2**exponent - 1
        assert any(pow(3, prime - 1, prime) != 1
                   for prime in (terminal, 2 * terminal - 1)), b
    print("Excluded pure negative layers with reduced index below 1,000.")


def verify_u889_exclusion():
    """Bound binary forest abundance by the possible terminal paths."""
    transfer = R**889
    target = Fraction(transfer, 2**(transfer.bit_length() - 1))
    lower = target * Fraction(2**32, 2**32 + 1)
    cutoff = 12_000_000
    assert transfer.bit_length() - 1 >= 32
    assert target < 1 + Fraction(1, 6433)
    assert 2 * R**3 - 1 > cutoff

    # Sum geometric tails for h >= 3, then for each h < 3 above cutoff.
    tail = Fraction(2 * R, (R - 1) * (R**3 - 1))
    terminals = set()
    for h in range(3):
        successor = 2 * R**h
        while successor - 1 <= cutoff:
            p = successor - 1
            if p > 6433 and p % 3 == 1 and successor % 5:
                if all(p % d for d in range(3, isqrt(p) + 1, 2)):
                    terminals.add(p)
            successor *= 2
        tail += Fraction(4, successor - 2)
    assert terminals == {8191, 16447, 131071, 263167, 524287, 528391, 2113567}

    without_8191 = tail + sum(Fraction(2, p - 1) for p in terminals - {8191})
    assert without_8191 < 1 - 1 / lower
    assert simple_abundance((8191, 16447)) > target

    # Below a multiplier of 32, no extra odd child or factor of 257 fits.
    # To avoid supplying 3, the multiplier then has to be 2 or 8.
    assert 2 * min(6434, R) > 32
    assert simple_abundance((8191, 2 * 8191 - 1)) > target
    assert (8 * 8191 - 1) % 7 == 0
    assert (2 * 131071 - 1) % 11 == 0
    assert (8 * 131071 - 1) % 13 == 0

    upper = tail + sum(Fraction(2, p - 1) for p in terminals - {8191, 16447, 131071})
    upper += Fraction(2, 32 * 8191 - 2)
    upper += Fraction(1, 131071) + Fraction(2, 32 * 131071 - 2)
    assert upper < 1 - Fraction(8192, 8191) / lower
    print("Excluded u=889 by the exact terminal and parent path bounds.")


def verify_prefix_forest_exclusions(allocations):
    """Check each closed static candidate on its constraining origin side."""
    sole = load_sole_branch()
    terminal_tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    repeated_cases = {
        (5056, 577), (5056, 1075), (5056, 3192), (5056, 3378),
        (4840, 312), (4840, 577), (4840, 703), (4840, 1075), (4840, 1201),
        (4840, 2169), (4840, 2489), (4840, 2987), (4840, 3378),
        (3528, 320), (3528, 569), (3528, 845), (3528, 933), (3528, 1209), (3528, 1458),
        (3528, 2125), (3528, 2142), (3528, 2489), (3528, 3014), (3528, 3031), (3528, 3378),
    }
    cases = COMPLEMENT_CASES | repeated_cases
    assert {(cutoff, u) for cutoff, u, _, _ in allocations} == cases
    for cutoff, u, binary, repeated in allocations:
        binary_target, repeated_target = transfer_targets(u)
        if (cutoff, u) in COMPLEMENT_CASES:
            side = "binary"
            primes, target = binary, binary_target
            # The binary cost is a - floor(log2(R**u)) and is nonnegative.
            minimum_a = (R**u).bit_length() - 1
            lower = target / (1 + Fraction(1, 2**minimum_a))
        else:
            side = "repeated"
            primes, target = repeated, repeated_target
            lower = target / (1 + Fraction(1, R**1024))
        states, horizon = exclude_forest_allocation(
            cutoff, primes, target, lower, terminal_tail, next_vertices
        )
        print(f"Excluded cutoff {cutoff}, u={u}, on the {side} side: {states} states, horizon {horizon}.")


def verify_repeated_layer_cuts():
    """Screen the initial cut and the wider windows for individual layers."""
    sole = load_sole_branch()
    terminal_tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    slack = 1 + Fraction(1, R**1024)
    width = (R**(TRANSFER_LIMIT + 1)).bit_length() - 1
    minimum_a = width + (8 - width) % 16
    binary_lower_factor = 1 + Fraction(1, 2**minimum_a)

    def exclude_cut_row(cutoff, j, primes, upper, lower, child, supplier_minimum):
        def restricted_vertices(roots, last, horizon, simple_supplier):
            for p, children, twos in next_vertices(roots, last, horizon, simple_supplier):
                if (p + 1) % 5 and (child not in children or p >= supplier_minimum):
                    yield p, children, twos

        states, horizon = exclude_forest_allocation(
            cutoff, primes, upper, lower, terminal_tail, restricted_vertices
        )
        print(f"Excluded compulsory cut {cutoff}, j={j}: {states} states, horizon {horizon}.")

    for cutoff, groups, child, supplier_minimum in PREFIXES:
        support = set().union(*groups)
        partitions = low_partitions(
            cutoff, groups, child, supplier_minimum, LAYER_LIMIT, slack=slack, extra_selected_cost=1
        )
        for j, selected in partitions:
            complement_target, selected_target = transfer_targets(j)
            if j in (44, 889, 5156) or (cutoff, j) in COMPLEMENT_CASES or (cutoff, j) in {
                (4840, 3690), (4840, 4081), (4840, 4579), (4840, 4658),
                (3528, 3947), (3528, 4223), (3528, 4587), (3528, 4631), (3528, 4836),
            }:
                primes = support - set(selected)
                upper = complement_target * slack
                lower = complement_target / (slack**2 * binary_lower_factor)
            else:
                primes = selected
                upper = selected_target * slack
                lower = selected_target / slack
            exclude_cut_row(cutoff, j, primes, upper, lower, child, supplier_minimum)
    print("Excluded the whole phase v_2(e)=10 in the three-prefix branch.")
    print(f"All repeated-side layer deficits satisfy j >= {LAYER_LIMIT + 1}.")

    ratio = Fraction(R, R - 1)
    assert ratio**(LAYER_LIMIT + 1) > 2**30 * slack
    assert ratio**10845 < 2**61
    print("Verified the repeated-layer cost bound: floor(u log2(257/256)) >= 31 tau(m) - 1.")


def verify_layers_without_small_primes():
    """Bound a repeated layer whose simple forest avoids the whole prefix."""
    sole = load_sole_branch()
    terminal_tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    slack = 1 + Fraction(1, R**1024)
    ratio = Fraction(R, R - 1)
    limit = 41780
    assert ratio**(limit + 1) > 2**234 * slack

    def restricted_vertices(roots, last, horizon, simple_supplier):
        for p, children, twos in next_vertices(roots, last, horizon, simple_supplier):
            if (p + 1) % 5:
                yield p, children, twos

    for cutoff, groups, _, _ in PREFIXES:
        support = set().union(*groups)
        assert {5, 19} <= support
        minimum_complement = Fraction(floor(WINDOW_SCALE * simple_abundance(support) / slack), WINDOW_SCALE)
        maximum_selected = Fraction(ceil(WINDOW_SCALE * slack / (1 - terminal_tail(cutoff, True))), WINDOW_SCALE)
        checked = 0
        transfer = R**HIGH_LAYER_LIMIT
        for _ in range(HIGH_LAYER_LIMIT + 1, limit + 1):
            transfer *= R
            dyadic = 1 << (transfer.bit_length() - 1)
            if transfer * minimum_complement.denominator <= dyadic * minimum_complement.numerator:
                continue
            if 2 * dyadic * maximum_selected.denominator > transfer * maximum_selected.numerator:
                continue
            target = Fraction(2 * dyadic, transfer)
            exclude_forest_allocation(
                cutoff, (), target * slack, target / slack, terminal_tail, restricted_vertices
            )
            checked += 1
        print(f"Cutoff {cutoff}: layers without small primes require j >= {limit + 1} ({checked} forest checks).")
    assert ratio**29869 < 2**168


def verify_two_layer_allocations():
    """Combine the two repeated-source cuts when the odd part is prime."""
    sole = load_sole_branch()
    terminal_tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    slack = 1 + Fraction(1, R**1024)
    binary_error = 1 + Fraction(1, 2**40040)
    limit = 15002
    widths = [0]
    transfer = 1
    for _ in range(limit):
        transfer *= R
        widths.append(transfer.bit_length() - 1)
    on_selected = {
        5056: {5547, 5733, 8143, 8348},
        4840: {5468, 5733, 7254},
        3528: {5112, 5200, 5476, 5725, 6089, 7281, 7298, 7645, 8170, 8534},
    }
    on_complement = {
        5056: {5156, 5342, 7957},
        4840: {5156, 5547, 6934},
        3528: {5156, 5520, 6392, 6409, 6934},
    }
    empty_lower = {5056: 22225, 4840: 22225, 3528: 6756}

    for case in PREFIXES:
        cutoff, groups, child, supplier_minimum = case
        support = set().union(*groups)
        cuts = {
            (j, frozenset(selected))
            for j, selected in low_partitions(
                *case, limit - LAYER_LIMIT - 1, slack=slack, extra_selected_cost=1
            )
            if j > LAYER_LIMIT and (selected or j >= empty_lower[cutoff])
        }
        ordered_cuts = sorted(cuts, key=lambda row: (row[0], tuple(sorted(row[1]))))
        routed_indices = on_selected[cutoff] | on_complement[cutoff]
        checked = set()

        def restricted_vertices(roots, last, horizon, simple_supplier):
            for p, children, twos in next_vertices(roots, last, horizon, simple_supplier):
                if (p + 1) % 5 and (child not in children or p >= supplier_minimum):
                    yield p, children, twos

        for u, repeated in low_partitions(*case, limit):
            if u < 10135:
                continue
            repeated = frozenset(repeated)
            for j, selected in ordered_cuts:
                other = u - j
                if j > other or not selected <= repeated or (other, repeated - selected) not in cuts:
                    continue
                if widths[u] != widths[j] + widths[other] + 1:
                    continue
                if cutoff == 4840 and u == 13690 and repeated == support:
                    if (u, frozenset()) not in checked:
                        target, _ = transfer_targets(u)
                        lower = target / (1 + Fraction(1, 2**widths[u]))
                        exclude_forest_allocation(
                            cutoff, (), target, lower, terminal_tail, restricted_vertices
                        )
                        checked.add((u, frozenset()))
                    continue

                pair = ((j, selected), (other, repeated - selected))
                chosen = next(
                    (row for row in pair if row[0] in routed_indices),
                    None,
                )
                assert chosen is not None, (cutoff, u, pair)
                if chosen in checked:
                    continue
                index, primes = chosen
                binary_target, selected_target = transfer_targets(index)
                if index in on_selected[cutoff]:
                    upper, lower = selected_target * slack, selected_target / slack
                else:
                    primes = support - primes
                    upper, lower = binary_target * slack, binary_target / (slack**2 * binary_error)
                exclude_forest_allocation(
                    cutoff, primes, upper, lower, terminal_tail, restricted_vertices
                )
                checked.add(chosen)
        print(f"Cutoff {cutoff}: excluded two-layer transfers through {limit} ({len(checked)} forest checks).")


def verify_power_of_two_root_constraints():
    """Check the periodic obstructions to a single repeated-seed root."""
    for prime, first, period in ((7, 19, 2), (127, 24, 6), (379, 20, 18), (997, 20, 82), (1801, 32, 60)):
        assert all(prime % d for d in range(2, isqrt(prime) + 1))
        value = pow(R, 2**first, prime)
        assert value == prime - 3 and pow(value, 2**period, prime) == value
        for cutoff, groups, _, _ in PREFIXES:
            support = set().union(*groups)
            assert prime <= cutoff
            if prime == 7:
                assert 223 in support and (223 + 1) % prime == 0
            else:
                assert prime not in support
    print("Verified five phase classes requiring at least two repeated-seed roots.")


def binary_suffix_residues(precision, prime, return_budget):
    """Enclose the root residues while accounting for the visible return."""
    modulus = 2**precision
    allowed = set(range(1, prime - 1))
    roots = {}
    stack = [(0, 0, 0, allowed)]
    while stack:
        spent, charge, constant, current_residues = stack.pop()
        coefficient = 2**spent * R**charge
        next_constant = constant + coefficient
        # A cost consuming the remaining bits hides the child modulo 2**precision.
        root = -next_constant % modulus
        if root % 16 == 1:
            roots.setdefault((root, charge), set()).update(
                (coefficient * q - constant) % prime for q in current_residues
            )
        for extra_charge in range(return_budget - charge + 1):
            # The cost and charge add to 1 modulo 4 on the residue-1 paths.
            first_cost = (1 - extra_charge) % 4 or 4
            for cost in range(first_cost, precision - spent, 4):
                multiplier = pow(2, cost, prime) * R**extra_charge % prime
                child_residues = {
                    q for q in allowed if (multiplier * q - 1) % prime in current_residues
                }
                if child_residues:
                    stack.append((spent + cost, charge + extra_charge, next_constant, child_residues))
    return roots

def two_binary_path_candidates(precision, return_budget):
    modulus = 2**precision
    seed_product = pow(R, -1, modulus)
    primes = (7, 11, 13)
    classes = (1, 2, 4, 7, 8, 11, 13, 14)
    possible = {}
    tables = [binary_suffix_residues(precision, prime, return_budget) for prime in primes]
    for (p, charge_p) in tables[0]:
        q = seed_product * pow(p, -1, modulus) % modulus
        for charge_q in range(return_budget - charge_p + 1):
            surviving = set(classes)
            for prime, table in zip(primes, tables):
                products = {
                    p_mod * q_mod % prime
                    for p_mod in table.get((p, charge_p), ())
                    for q_mod in table.get((q, charge_q), ())
                }
                surviving = {
                    index for index in surviving
                    if (pow(2, 8 * index, prime) + 1) * pow(R, -1, prime) % prime in products
                }
                if not surviving:
                    break
            if surviving:
                pair = tuple(sorted((p, q)))
                possible.setdefault(pair, set()).update(surviving)
    return possible


def decoded_binary_prefixes(prime_residue, precision, return_budget, root_mod5):
    """Decode the visible unary edges and track their residues modulo 5."""
    stack = [(prime_residue, precision, 0, root_mod5, ())]
    while stack:
        residue, width, charge, mod5, edges = stack.pop()
        if (residue + 1) % 2**width == 0:
            yield edges, charge
            continue
        cost = twos(residue + 1)
        next_width = width - cost
        modulus = 2**next_width
        # Both endpoints are 1 modulo 3, so cost plus charge is odd.
        for edge_charge in range((1 - cost) % 2, return_budget - charge + 1, 2):
            child_mod5 = (mod5 + 1) * pow(2, -(cost + edge_charge), 5) % 5
            # Outside the prefix, 19 already supplies 5.
            if child_mod5 not in (1, 2, 3):
                continue
            child = ((residue + 1) >> cost) * pow(R**edge_charge, -1, modulus) % modulus
            stack.append((
                child, next_width, charge + edge_charge, child_mod5, edges + ((cost, edge_charge),)
            ))


@lru_cache(maxsize=100000)
def binary_prefix_root_residues(edges, modulus):
    allowed = set(range(1, modulus - 1))
    residues = allowed
    for cost, charge in reversed(edges):
        multiplier = pow(2, cost, modulus) * pow(R, charge, modulus)
        residues = {(multiplier * q - 1) % modulus for q in residues} & allowed
    return residues


@lru_cache(maxsize=100000)
def binary_pair_products(left, right, prime):
    return {
        x * y % prime
        for x in binary_prefix_root_residues(left, prime)
        for y in binary_prefix_root_residues(right, prime)
    }


def lift_unary_pair(return_budget, depth, root_residues_mod5, numerator, denominator,
                    odd_products, classes, first_precision, first_residues):
    """Lift a pair whose dyadic product and odd-modulus target tables are known."""
    lifts = set(first_residues)
    for precision in range(first_precision + 1, depth + 1):
        modulus = 2**precision
        next_lifts = set()
        for old in lifts:
            for p in (old, old + modulus // 2):
                q = numerator * pow(denominator * p, -1, modulus) % modulus
                for left, charge_p in decoded_binary_prefixes(
                    p, precision, return_budget, root_residues_mod5[0]
                ):
                    for right, _ in decoded_binary_prefixes(
                        q, precision, return_budget - charge_p, root_residues_mod5[1]
                    ):
                        surviving = set(classes)
                        for prime, target in odd_products.items():
                            products = binary_pair_products(left, right, prime)
                            surviving = {
                                index for index in surviving if target[index] in products
                            }
                            if not surviving:
                                break
                        if surviving:
                            next_lifts.add(p)
        lifts = next_lifts
        if not lifts:
            break
    return lifts


def lift_binary_prefixes(return_budget, depth, root_residues_mod5):
    primes = (7, 11, 13, 17, 31)
    classes = (1, 2, 4, 7, 8, 11, 13, 14)
    assert all(pow(2, 120, prime) == 1 for prime in primes)
    seed_residues = {
        prime: {
            index: (pow(2, 8 * index, prime) + 1) * pow(R, -1, prime) % prime
            for index in classes
        }
        for prime in primes
    }
    return lift_unary_pair(
        return_budget, depth, root_residues_mod5, 1, R, seed_residues, classes, 5, (1, 17)
    )


def verify_merged_binary_paths():
    """Check all six-unit prefixes for one stem ending at a fork."""
    primes = (7, 11, 13, 17)
    classes = (1, 2, 4, 7, 8, 11, 13, 14)
    depth = 119
    assert all(pow(2, 120, prime) == 1 for prime in (*primes, 5))
    assert all({11, 13, 17}.isdisjoint(set.union(*components)) for _, components, _, _ in PREFIXES)

    def residue(numerator, denominator, spent, index, modulus):
        return (pow(2, 8 * index - spent, modulus) + numerator) * pow(denominator, -1, modulus) % modulus

    # Actual node = (2**(8*index-spent) + numerator) / denominator.
    stack = [(1, R, 0, 6, classes)]
    stems = 0
    forks = 0
    while stack:
        numerator, denominator, spent, remaining, possible = stack.pop()
        if residue(numerator, denominator, spent, 1, 5) not in (1, 2, 3):
            continue
        eligible = tuple(
            index for index in possible
            if all(residue(numerator, denominator, spent, index, p) not in (0, p-1) for p in primes)
        )
        if not eligible:
            continue
        stems += 1
        assert stems <= 10
        cost = twos(numerator + denominator)
        next_spent = spent + cost
        assert next_spent + depth <= 8 * 19
        next_numerator = (numerator + denominator) >> cost
        for charge in range((1 - cost) % 2, remaining + 1, 2):
            next_denominator = denominator * R**charge
            next_remaining = remaining - charge
            stack.append((next_numerator, next_denominator, next_spent, next_remaining, eligible))
            targets = {
                prime: {
                    index: residue(next_numerator, next_denominator, next_spent, index, prime)
                    for index in eligible
                }
                for prime in primes
            }
            mod5 = residue(next_numerator, next_denominator, next_spent, 1, 5)
            for left in (1, 2, 3):
                for right in range(left, 4):
                    if left * right % 5 == mod5:
                        forks += 1
                        assert not lift_unary_pair(
                            next_remaining, depth, (left, right),
                            next_numerator, next_denominator, targets, eligible, 1, (1,)
                        )
    assert (stems, forks) == (10, 80)
    print("Verified the merged binary paths with up to six returns.")


def verify_binary_suffixes():
    assert all(pow(2, 8 * 15, p) == 1 for p in (7, 11, 13))
    assert not two_binary_path_candidates(26, 0)
    candidates = two_binary_path_candidates(28, 1)
    assert candidates == {(29476737, 64944001): {11}}
    lifts = {p for p, _ in candidates}
    for precision, expected in (
        (29, {29476737}), (30, {29476737}), (31, {1103218561}),
        (32, {3250702209}), (33, set()),
    ):
        modulus = 2**precision
        lifts = {
            p
            for old in lifts
            for p in (old, old + modulus // 2)
            if any(
                next(decoded_binary_prefixes(pow(R * p, -1, modulus), precision, 1 - charge, 1), None)
                is not None
                for _, charge in decoded_binary_prefixes(p, precision, 1, 1)
            )
        }
        assert lifts == expected
    assert not lift_binary_prefixes(10, 85, (1, 1))
    assert not lift_binary_prefixes(10, 47, (2, 3))

    low_digits = -pow(R, -1, 2**20) % 2**20
    assert [i for i in range(20) if low_digits >> i & 1] == [*range(8), *range(16, 20)]
    allowed = set(range(1, 10))
    possible = allowed
    inverse_two = pow(2, -1, 11)
    for _ in range(7):
        possible = {q for q in allowed if (q + 1) * inverse_two % 11 in possible}
    assert possible == {1, 6}
    possible = {(q + 255) * pow(2**16, -1, 11) % 11 for q in possible}
    for _ in range(3):
        possible = {(q + 1) * inverse_two % 11 for q in possible} & allowed
    assert not possible
    print("Verified the modular restrictions on disjoint binary paths with up to ten returns.")
    verify_merged_binary_paths()


def verify_layer_collisions(survivors):
    """Exclude exceptional allocations using disjoint simple support."""
    sole = load_sole_branch()
    tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    slack = 1 + Fraction(1, R**1024)
    binary_error = 1 + Fraction(1, 2**28040)
    repeated = (3, 5, 7, 19, 223, 607)
    assert survivors == [
        (5056, 5342, repeated), (4840, 5342, repeated),
        (4840, 6756, (4111,)), (4840, 8348, (31, 4111)), (4840, 9735, (7, 31, 223)),
        (4840, 13113, (7, 31, 223, 4111)), (4840, 13504, (31,)),
        (4840, 15859, (3, 5, 19, 31, 607)), (4840, 18269, (7, 31, 223)),
        (4840, 22038, (31, 4111)),
        (4840, 35211, (3, 5, 7, 19, 223, 607, 4111)), (4840, 38012, (7, 223, 4111)),
        (4840, 38980, (3, 5, 19, 607, 4111)), (4840, 39604, (7, 31, 223, 4111)),
        (3528, 6756, ()), (3528, 7965, (7, 223, 1783)), (3528, 8578, (3, 5, 19)),
        (3528, 16499, (7, 223, 1783)), (3528, 20082, (31, 991)),
        (3528, 20099, (3, 5, 7, 19, 223, 1783)),
        (3528, 21291, (7, 31, 223, 991, 1783)), (3528, 23824, ()), (3528, 27424, (3, 5, 19)),
        (3528, 30394, (31, 991)), (3528, 31603, (7, 31, 223, 991, 1783)),
        (3528, 33772, (31, 991)), (3528, 34981, (7, 31, 223, 991, 1783)),
        (3528, 35594, (3, 5, 19, 31, 991)), (3528, 36759, (7, 31, 223, 991, 1783)),
        (3528, 38581, (3, 5, 7, 19, 31, 223, 991, 1783)),
    ]
    supplier_bounds = {cutoff: (child, minimum) for cutoff, _, child, minimum in PREFIXES}

    def exclude(cutoff, index, primes, repeated_side=False, forbidden=(), required=None):
        child, minimum = supplier_bounds[cutoff]
        binary_target, repeated_target = transfer_targets(index)
        if repeated_side:
            upper, lower = repeated_target * slack, repeated_target / slack
        else:
            upper = binary_target * slack
            lower = binary_target / (slack**2 * binary_error)

        def restricted_vertices(roots, last, horizon, simple_supplier):
            for p, children, twos in next_vertices(roots, last, horizon, simple_supplier):
                if required is not None and last < required < p:
                    continue
                if (p + 1) % 5 == 0 or p in forbidden:
                    continue
                if child in children and p < minimum:
                    continue
                yield p, children, twos

        return exclude_forest_allocation(cutoff, primes, upper, lower, tail, restricted_vertices)

    exclude(5056, 5342, (31, 3967))
    binary = (31, 4111)
    mandatory_repeated = {131071, 263167, 524287, 528391}
    exclude(4840, 5342, binary, forbidden={8191, 8221})
    for q in sorted(mandatory_repeated):
        exclude(4840, 5342, repeated, repeated_side=True, forbidden={q})
    exclude(4840, 5342, binary, forbidden={263167}, required=8221)
    exclude(4840, 5342, binary, forbidden=mandatory_repeated, required=8191)

    complement = (3, 5, 7, 19, 31, 223, 607)
    mandatory_repeated = {263167, 524287, 528391}
    for q in sorted(mandatory_repeated):
        exclude(4840, 6756, (4111,), repeated_side=True, forbidden={q})
    exclude(4840, 6756, complement, forbidden={131071, 16447})
    for q in (131071, 16447):
        exclude(4840, 6756, complement, forbidden=mandatory_repeated, required=q)

    exclude(3528, 6756, (), repeated_side=True, forbidden={8191})
    exclude(3528, 6756, (3, 5, 7, 19, 31, 223, 991, 1783), forbidden={8191})
    exclude(3528, 7965, (7, 223, 1783), repeated_side=True, forbidden={131071})
    exclude(3528, 7965, (3, 5, 19, 31, 991), forbidden={131071})
    exclude(4840, 8348, (31, 4111), repeated_side=True, forbidden={16842751})
    exclude(4840, 8348, (3, 5, 7, 19, 223, 607), forbidden={16842751})
    exclude(3528, 8578, (3, 5, 19), repeated_side=True, forbidden={8191})
    exclude(3528, 8578, (7, 31, 223, 991, 1783), forbidden={8191})
    exclude(4840, 9735, (7, 31, 223), repeated_side=True, forbidden={16842751})
    exclude(4840, 9735, (3, 5, 19, 607, 4111), forbidden={16842751})
    mandatory_complement = {2147483647, 2164293631, 4311744511}
    for q in sorted(mandatory_complement):
        exclude(4840, 13113, (3, 5, 19, 607), forbidden={q})
    exclude(4840, 13113, (7, 31, 223, 4111), repeated_side=True, forbidden=mandatory_complement)
    exclude(4840, 13504, (31,), repeated_side=True, forbidden={131071})
    exclude(4840, 13504, (3, 5, 7, 19, 223, 607, 4111), forbidden={131071})
    mandatory_repeated = {131071, 524287}
    for q in sorted(mandatory_repeated):
        exclude(4840, 15859, (3, 5, 19, 31, 607), repeated_side=True, forbidden={q})
    exclude(4840, 15859, (7, 223, 4111), forbidden=mandatory_repeated)
    exclude(3528, 16499, (7, 223, 1783), repeated_side=True, forbidden={16447})
    exclude(3528, 16499, (3, 5, 19, 31, 991), forbidden={16447})
    exclude(4840, 18269, (7, 31, 223), repeated_side=True, forbidden={131071})
    exclude(4840, 18269, (3, 5, 19, 607, 4111), forbidden={131071})
    mandatory_complement = {528391, 16842751}
    for q in sorted(mandatory_complement):
        exclude(3528, 20082, (3, 5, 7, 19, 223, 1783), forbidden={q})
    exclude(3528, 20082, (31, 991), repeated_side=True, forbidden=mandatory_complement)
    exclude(3528, 20099, (3, 5, 7, 19, 223, 1783), repeated_side=True, forbidden={131071})
    exclude(3528, 20099, (31, 991), forbidden={131071})
    exclude(4840, 22038, (31, 4111), repeated_side=True, forbidden={524287})
    exclude(4840, 22038, (3, 5, 7, 19, 223, 607), forbidden={524287})
    exclude(3528, 21291, (7, 31, 223, 991, 1783), repeated_side=True, forbidden={263167})
    exclude(3528, 21291, (3, 5, 19), forbidden={263167})
    exclude(3528, 23824, (), repeated_side=True, forbidden={131071})
    exclude(3528, 23824, (3, 5, 7, 19, 31, 223, 991, 1783), forbidden={131071})
    exclude(3528, 27424, (3, 5, 19), repeated_side=True, forbidden={131071})
    exclude(3528, 27424, (7, 31, 223, 991, 1783), forbidden={131071})
    exclude(3528, 30394, (31, 991), repeated_side=True, forbidden={8191})
    exclude(3528, 30394, (3, 5, 7, 19, 223, 1783), forbidden={8191})
    exclude(3528, 31603, (7, 31, 223, 991, 1783), repeated_side=True, forbidden={131071})
    exclude(3528, 31603, (3, 5, 19), forbidden={131071})
    for cutoff, index, left, right, prime in (
        (4840, 35211, (3, 5, 7, 19, 223, 607, 4111), (31,), 131071),
        (4840, 38012, (7, 223, 4111), (3, 5, 19, 31, 607), 263167),
        (4840, 39604, (7, 31, 223, 4111), (3, 5, 19, 607), 524287),
        (3528, 33772, (31, 991), (3, 5, 7, 19, 223, 1783), 8191),
        (3528, 34981, (7, 31, 223, 991, 1783), (3, 5, 19), 8191),
        (3528, 35594, (3, 5, 19, 31, 991), (7, 223, 1783), 8191),
        (3528, 36759, (7, 31, 223, 991, 1783), (3, 5, 19), 131071),
        (3528, 38581, (3, 5, 7, 19, 31, 223, 991, 1783), (), 131071),
    ):
        exclude(cutoff, index, left, repeated_side=True, forbidden={prime})
        exclude(cutoff, index, right, forbidden={prime})
    mandatory_complement = {1048573, 16842751}
    for q in sorted(mandatory_complement):
        exclude(4840, 38980, (7, 31, 223), forbidden={q})
    exclude(4840, 38980, (3, 5, 19, 607, 4111), repeated_side=True, forbidden=mandatory_complement)
    print("Excluded exceptional allocations using prime collisions.")


def verify_additional_layer_deficits():
    """Exhaust the other allocations, including the wider layer windows."""
    limit = HIGH_LAYER_LIMIT
    sole = load_sole_branch()
    tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    slack = 1 + Fraction(1, R**1024)
    binary_error = 1 + Fraction(1, 2**28040)
    binary_cases = {
        (5056, 5547), (5056, 7957), (5056, 8143), (5056, 8925), (5056, 9111),
        (5056, 9423), (5056, 9609),
        (5056, 13690), (5056, 14081), (5056, 17957),
        (5056, 18846),
        (5056, 22615), (5056, 22801),
        (5056, 25914), (5056, 26882), (5056, 27068), (5056, 27380),
        (5056, 27566), (5056, 27771), (5056, 27957),
        (5056, 30181), (5056, 31647), (5056, 32038),
        (5056, 34448), (5056, 35337), (5056, 35914), (5056, 36100), (5056, 36305),
        (5056, 36491), (5056, 36803), (5056, 39106),
        (4840, 5547), (4840, 6365), (4840, 6436), (4840, 6934), (4840, 7831),
        (4840, 7957), (4840, 8222), (4840, 8720), (4840, 8925), (4840, 9237),
        (4840, 9423), (4840, 9609), (4840, 9814), (4840, 10312), (4840, 10703),
        (4840, 12489),
        (4840, 13690), (4840, 14081), (4840, 15788), (4840, 16677), (4840, 16882), (4840, 17957),
        (4840, 18348), (4840, 18846), (4840, 19237), (4840, 19735),
        (4840, 21149), (4840, 22615), (4840, 22801), (4840, 23113), (4840, 24002),
        (4840, 25914), (4840, 26882), (4840, 27380), (4840, 27771),
        (4840, 28269), (4840, 30055), (4840, 30181), (4840, 31647), (4840, 32038),
        (4840, 33425), (4840, 34448), (4840, 35914), (4840, 36305), (4840, 36803),
        (4840, 37194), (4840, 39106),
        (3528, 5520), (3528, 6045), (3528, 6392), (3528, 6409), (3528, 6934),
        (3528, 7298), (3528, 7601), (3528, 8214), (3528, 8490), (3528, 8854),
        (3528, 9423), (3528, 9467), (3528, 9787), (3528, 10312), (3528, 10356),
        (3528, 10659), (3528, 10676),
        (3528, 11201), (3528, 11565), (3528, 11868), (3528, 12232),
        (3528, 12481), (3528, 12757),
        (3528, 13370), (3528, 13690), (3528, 13734), (3528, 14054), (3528, 14579),
        (3528, 14926), (3528, 14943),
        (3528, 15832), (3528, 16135), (3528, 16357), (3528, 16748),
        (3528, 17112), (3528, 17637), (3528, 17913), (3528, 17957),
        (3528, 18321), (3528, 18526), (3528, 18846), (3528, 19735),
        (3528, 21379), (3528, 21904), (3528, 22588), (3528, 23069), (3528, 23113), (3528, 24002),
        (3528, 24349), (3528, 24891), (3528, 25238), (3528, 25646), (3528, 26171),
        (3528, 26447), (3528, 26855), (3528, 27060), (3528, 27380), (3528, 27744),
        (3528, 28269), (3528, 28616), (3528, 29505), (3528, 29825), (3528, 30438),
        (3528, 31327), (3528, 31647), (3528, 32011), (3528, 32216), (3528, 32536), (3528, 32900),
        (3528, 33425), (3528, 34456), (3528, 34705), (3528, 35069), (3528, 35914),
        (3528, 36278), (3528, 36803), (3528, 37150), (3528, 37372), (3528, 38723), (3528, 38972),
    }
    repeated_cases = {
        (5056, 5733), (5056, 8348), (5056, 8534), (5056, 9814), (5056, 10000),
        (5056, 12224), (5056, 12410), (5056, 12615), (5056, 12801),
        (5056, 13113), (5056, 13299), (5056, 13876), (5056, 14267),
        (5056, 16882), (5056, 17068), (5056, 17380), (5056, 17566),
        (5056, 18143), (5056, 18348), (5056, 18534), (5056, 19032),
        (5056, 21149), (5056, 21335), (5056, 21647), (5056, 21833), (5056, 22038),
        (5056, 22224), (5056, 23113), (5056, 23299),
        (5056, 26100), (5056, 26305), (5056, 26491),
        (5056, 30367), (5056, 30572), (5056, 30758), (5056, 31833), (5056, 32224),
        (5056, 34634), (5056, 34839), (5056, 35025), (5056, 35523),
        (5056, 36989), (5056, 39292), (5056, 39604), (5056, 39790),
        (4840, 5468), (4840, 5733), (4840, 6045), (4840, 7254), (4840, 8143),
        (4840, 8534), (4840, 9111), (4840, 10000), (4840, 10126),
        (4840, 11023), (4840, 11201), (4840, 11521), (4840, 11912), (4840, 12224),
        (4840, 12410), (4840, 12615), (4840, 12801), (4840, 12987),
        (4840, 13299), (4840, 13876), (4840, 14002), (4840, 14267), (4840, 14393),
        (4840, 14970), (4840, 15290), (4840, 15468),
        (4840, 16179), (4840, 16756), (4840, 17068), (4840, 17254), (4840, 17380),
        (4840, 17566), (4840, 17645),
        (4840, 18143), (4840, 18534), (4840, 18660), (4840, 19032),
        (4840, 20055), (4840, 20126), (4840, 20446),
        (4840, 21335), (4840, 21521), (4840, 21647), (4840, 21833), (4840, 21912),
        (4840, 22224), (4840, 22536), (4840, 22927), (4840, 23299), (4840, 23425),
        (4840, 24322), (4840, 24393), (4840, 24713), (4840, 25211), (4840, 25602),
        (4840, 25788), (4840, 26100), (4840, 26179), (4840, 26305), (4840, 26491),
        (4840, 26677), (4840, 27068), (4840, 27194), (4840, 27566), (4840, 27692), (4840, 27957),
        (4840, 28660), (4840, 28980), (4840, 29158), (4840, 29478), (4840, 30367),
        (4840, 30446), (4840, 30572), (4840, 30758), (4840, 30944), (4840, 31070),
        (4840, 31461), (4840, 31833), (4840, 31959), (4840, 32224), (4840, 32350), (4840, 32927),
        (4840, 33247), (4840, 33745), (4840, 34136), (4840, 34634), (4840, 34713),
        (4840, 34839), (4840, 35025), (4840, 35337), (4840, 35523), (4840, 35602),
        (4840, 36100), (4840, 36226), (4840, 36491), (4840, 36617), (4840, 36989),
        (4840, 37692), (4840, 38083), (4840, 38403), (4840, 39292), (4840, 39478),
        (4840, 39790), (4840, 39869), (4840, 39995),
        (3528, 5476), (3528, 5725), (3528, 6089), (3528, 7281), (3528, 7645), (3528, 8170),
        (3528, 8534), (3528, 9103), (3528, 9379), (3528, 9743), (3528, 9992),
        (3528, 11023), (3528, 11548), (3528, 11912), (3528, 12437), (3528, 12801),
        (3528, 12845),
        (3528, 13121), (3528, 13646), (3528, 14010), (3528, 14259), (3528, 14535),
        (3528, 14623), (3528, 15290), (3528, 15468),
        (3528, 15815), (3528, 16179), (3528, 16704), (3528, 17024), (3528, 17068),
        (3528, 17388), (3528, 17593),
        (3528, 18001), (3528, 18277), (3528, 18802), (3528, 18890), (3528, 19210),
        (3528, 19415), (3528, 19557), (3528, 20446), (3528, 20624),
        (3528, 20766), (3528, 20971), (3528, 21335), (3528, 21655), (3528, 21860),
        (3528, 22180), (3528, 22224), (3528, 22268), (3528, 22544), (3528, 22793),
        (3528, 23157), (3528, 23433), (3528, 23477), (3528, 23682), (3528, 24046),
        (3528, 24366), (3528, 24713), (3528, 25033), (3528, 25255), (3528, 25558),
        (3528, 25602), (3528, 25922), (3528, 26127), (3528, 26491), (3528, 26535),
        (3528, 26811), (3528, 27336), (3528, 27700), (3528, 27949),
        (3528, 28313), (3528, 28633), (3528, 28980), (3528, 29158), (3528, 29522),
        (3528, 29869), (3528, 30189), (3528, 30714), (3528, 30758), (3528, 30802),
        (3528, 31078), (3528, 31691), (3528, 31967), (3528, 32580), (3528, 32883),
        (3528, 33247), (3528, 33789), (3528, 34092), (3528, 34136), (3528, 34661),
        (3528, 35025), (3528, 35345), (3528, 35550), (3528, 35870), (3528, 35958),
        (3528, 36234), (3528, 36483), (3528, 36847), (3528, 37167), (3528, 37514),
        (3528, 37692), (3528, 38039), (3528, 38056), (3528, 38359), (3528, 38403),
        (3528, 38928), (3528, 39248), (3528, 39292), (3528, 39336), (3528, 39612),
        (3528, 39817), (3528, 39861),
    }
    checked = set()
    collision_rows = []

    for case in PREFIXES:
        cutoff, groups, child, supplier_minimum = case
        support = set().union(*groups)

        def restricted_vertices(roots, last, horizon, simple_supplier):
            for p, children, twos in next_vertices(roots, last, horizon, simple_supplier):
                if (p + 1) % 5 and (child not in children or p >= supplier_minimum):
                    yield p, children, twos

        for u, repeated in low_partitions(
            *case, limit, slack=slack, extra_selected_cost=1, start=LAYER_LIMIT + 1
        ):
            row = (cutoff, u)
            if row in COLLISION_ALLOCATIONS:
                collision_rows.append((cutoff, u, repeated))
                continue
            binary_target, repeated_target = transfer_targets(u)
            if row in binary_cases:
                primes = support - set(repeated)
                upper = binary_target * slack
                lower = binary_target / (slack**2 * binary_error)
            else:
                assert row in repeated_cases, (row, repeated)
                primes = repeated
                upper, lower = repeated_target * slack, repeated_target / slack
            exclude_forest_allocation(cutoff, primes, upper, lower, tail, restricted_vertices)
            checked.add(row)
    assert checked == binary_cases | repeated_cases
    verify_layer_collisions(collision_rows)
    width = (R**(limit + 1)).bit_length() - 1
    assert width == 320232 and width + (8 - width) % 16 == 320232
    ratio = Fraction(R, R - 1)
    assert ratio**(limit + 1) > 2**224 * slack
    two_layer_width = (R**(2 * (limit + 1))).bit_length() - 1
    assert two_layer_width + (8 - two_layer_width) % 16 == 640472
    print(f"Excluded all {len(checked)} remaining allocations through deficit {limit}.")


def verify():
    verify_full_low_screen()
    verify_higher_exponent_exclusions()
    transfers = set()
    allocations = []
    for index, case in enumerate(PREFIXES):
        small = low_partitions(*case, limit=185)
        assert small == ([] if index < 2 else [(44, (3, 5, 19))])
        broader = low_partitions(*case, limit=TRANSFER_LIMIT)
        remaining = sorted({u for u, _ in broader if u >= 186})
        support = set().union(*case[1])
        for u, repeated in broader:
            if u >= 186 and u != 889:
                allocations.append((case[0], u, support - set(repeated), repeated))
        transfers.update(remaining)
        print(f"Prefix cutoff {case[0]}, static candidates u through {TRANSFER_LIMIT}: {remaining}")
    print(f"Excluded u=44 in {exclude_exceptional_partition()}.")
    print("All three prefixes require u >= 186.")
    verify_layer_rounding({u for u in transfers if u <= 1024})
    verify_pure_layer_screen()
    verify_u889_exclusion()
    verify_prefix_forest_exclusions(allocations)
    print(f"All three prefixes require u >= {TRANSFER_LIMIT + 1}.")
    verify_repeated_layer_cuts()
    verify_two_layer_allocations()
    verify_power_of_two_root_constraints()
    verify_binary_suffixes()
    verify_additional_layer_deficits()
    verify_layers_without_small_primes()


if __name__ == "__main__":
    verify()
