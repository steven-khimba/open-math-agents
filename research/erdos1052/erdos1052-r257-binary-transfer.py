"""Check binary transfers in the three sole-257 prefixes of PR 97724."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path


R = 257
TRANSFER_LIMIT = 3500
OPEN_TRANSFER = (4840, 2169)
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


def low_partitions(cutoff, groups, child, supplier_minimum, limit, binary_slack=1):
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
    for u in range(1, limit + 1):
        transfer = R**u
        width = transfer.bit_length()
        target = Fraction(2**width, transfer)
        binary_target = (2 / target) * binary_slack
        for repeated_side, repeated_low, binary_low, spent, special in allocations:
            if spent > width or repeated_low >= target or binary_low >= binary_target:
                continue
            tail = special * Fraction(cutoff + 1, cutoff)**(width - spent)
            if repeated_low * Fraction(R*R + 1, R*R) * tail >= target:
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
            assert horizon < 2**60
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
        474989023199233: (5, {2: 44, 3: 3}),
        342625415401046017: (5, {2: 46, 3: 2, 541: 1}),
        31525197391593473: (3, {2: 52, 7: 1}),
        235541: (2, {2: 2, 5: 1, 11777: 1}),
        11923211009: (3, {2: 8, 4337: 1, 10739: 1}),
    })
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
    print("Also excluded v_2(e) = 43, 45 and 48.")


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
    binary_cases = {
        (5056, 391), (4840, 186), (4840, 391), (4840, 1778), (4840, 2098), (4840, 3192),
        (3528, 364), (3528, 1253), (3528, 1600), (3528, 1778), (3528, 2667),
        (3528, 2809), (3528, 3334), (3528, 3422),
    }
    repeated_cases = {
        (5056, 577), (5056, 1075), (5056, 3192), (5056, 3378),
        (4840, 312), (4840, 577), (4840, 703), (4840, 1075), (4840, 1201),
        (4840, 2489), (4840, 2987), (4840, 3378),
        (3528, 320), (3528, 569), (3528, 845), (3528, 933), (3528, 1209), (3528, 1458),
        (3528, 2125), (3528, 2142), (3528, 2489), (3528, 3014), (3528, 3031), (3528, 3378),
    }
    cases = binary_cases | repeated_cases
    assert {(cutoff, u) for cutoff, u, _, _ in allocations} == cases | {OPEN_TRANSFER}
    for cutoff, u, binary, repeated in allocations:
        if (cutoff, u) == OPEN_TRANSFER:
            verify_u2169_restrictions(binary, repeated, terminal_tail, next_vertices)
            continue
        binary_target, repeated_target = transfer_targets(u)
        if (cutoff, u) in binary_cases:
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


def verify_u2169_restrictions(binary, repeated, terminal_tail, next_vertices):
    """Use the next prescribed support prime to narrow the remaining allocation."""
    assert binary == {7, 223, 4111}
    assert repeated == (3, 5, 19, 31, 607)
    target, repeated_target = transfer_targets(2169)
    lower = target / (1 + Fraction(1, 2**((R**2169).bit_length() - 1)))
    assert 32887 + 1 == 8 * 4111
    assert 16447 + 1 == 64 * R
    assert 8191 + 1 == 2**13
    assert 8221 + 1 == 2 * 4111
    assert simple_abundance(binary | {8191, 8221}) > target
    assert simple_abundance((*repeated, 8191)) > repeated_target
    assert simple_abundance((*repeated, 8221)) > repeated_target

    def exclude_with_requirements(primes, upper, lower_bound, forced=None, absent=()):
        initial = set(primes)
        if forced is not None:
            initial.add(forced)

        def restricted_vertices(roots, last, horizon, simple_supplier):
            for p, children, twos in next_vertices(roots, last, horizon, simple_supplier):
                if p != forced and p not in absent and (223 not in children or p >= 1079542):
                    yield p, children, twos

        return exclude_forest_allocation(
            4840, initial, upper, lower_bound, terminal_tail, restricted_vertices
        )

    for forced in (16447, 32887):
        states, horizon = exclude_with_requirements(binary, target, lower, forced=forced)
        print(f"Excluded binary prime {forced} for u=2169: {states} states, horizon {horizon}.")

    repeated_lower = repeated_target / (1 + Fraction(1, R**1024))
    for forced, absent in ((8191, 263167), (8221, 131071)):
        exclude_with_requirements(binary, target, lower, forced=forced, absent=(absent,))
        print(f"Binary prime {forced} forces {absent} for u=2169.")

    exclude_with_requirements(repeated, repeated_target, repeated_lower, absent=(263167,))
    exclude_with_requirements(repeated, repeated_target, repeated_lower, absent=(131071, 16447))
    for p in (253951, 263167, 35737357524991):
        exclude_with_requirements(repeated, repeated_target, repeated_lower, forced=16447, absent=(p,))
    print("Transfer u=2169 forces 16447, 253951, 263167 and 35737357524991 on the repeated side.")


def verify_level_ten_cut():
    """Exclude the closed forest cut from (257**1024 + 1) / 2."""
    sole = load_sole_branch()
    terminal_tail, next_vertices = sole.tail_helpers(R, sole.load_helper("fifth-core"))
    cut_exponent = 1024
    slack = 1 + Fraction(1, R**cut_exponent)
    binary_lower_factor = 1 + Fraction(1, 2**17368)
    minimum_a = (R**OPEN_TRANSFER[1]).bit_length() - 1
    assert minimum_a + (8 - minimum_a) % 16 == 17368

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
            cutoff, groups, child, supplier_minimum, cut_exponent, binary_slack=slack
        )
        for j, selected in partitions:
            complement_target, selected_target = transfer_targets(j)
            if j in (44, 186, 364, 391, 889):
                primes = support - set(selected)
                upper = complement_target * slack
                lower = complement_target / binary_lower_factor
            else:
                primes = selected
                upper = selected_target
                lower = selected_target / slack
            exclude_cut_row(cutoff, j, primes, upper, lower, child, supplier_minimum)
    print("Excluded the whole phase v_2(e)=10 in the three-prefix branch.")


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
    cutoff, u = OPEN_TRANSFER
    print(f"Through {TRANSFER_LIMIT}, only u={u} at cutoff {cutoff} remains open.")
    verify_level_ten_cut()


if __name__ == "__main__":
    verify()
