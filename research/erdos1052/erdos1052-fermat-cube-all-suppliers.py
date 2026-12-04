"""Exact necessary-condition replay for two suppliers of a Fermat seed cube.

This extends `erdos1052-two-square-supplier-replay.py` to every prime-power
supplier below `p**3`. It is a rejection certificate, rather than a completion
search. Every survivor satisfies the forced descending tail, fixed-row
valuation capacities, and the total dyadic budget.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def dyadic_cost(row):
    return valuation(row + 1, 2)


@cache
def odd_factors(value):
    factors = {}
    while value % 2 == 0:
        value //= 2
    divisor = 3
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 2
    if value > 1:
        factors[value] = 1
    return factors


def integer_nth_root(value, exponent):
    """Largest integer whose exponent-th power is at most value."""
    low, high = 0, 1
    while high**exponent <= value:
        high *= 2
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**exponent <= value:
            low = middle
        else:
            high = middle
    return low


def supplier_rows(prime):
    """Prime powers x < p^3 with v_p(x + 1) = 1."""
    seed = prime**3
    suppliers = []
    exponent = 1
    while 3**exponent < seed:
        base_limit = integer_nth_root(seed - 1, exponent)
        roots = [
            residue
            for residue in range(1, prime)
            if (pow(residue, exponent, prime) + 1) % prime == 0
        ]
        for residue in roots:
            first = residue if residue % 2 else residue + prime
            for base in range(first, base_limit + 1, 2 * prime):
                if base == 1 or odd_factors(base) != {base: 1}:
                    continue
                row = base**exponent
                if valuation(row + 1, prime) != 1:
                    continue
                suppliers.append(
                    (row, base, exponent, dyadic_cost(row), Counter(odd_factors(row + 1)))
                )
        exponent += 1
    return sorted(suppliers)


def could_force_upper_row(smaller, larger, seed_output, prime):
    """Cheap exact test for whether the combined ledger has a row above y."""
    ledger = seed_output + smaller[4] + larger[4]
    ledger.pop(prime, None)
    return any(base**exponent > larger[0] for base, exponent in ledger.items())


def replay_pair(
    prime,
    smaller,
    larger,
    seed_output,
    budget,
    check_lower_closure=True,
):
    """Return a rejection reason and certificate data for a supplier pair."""
    available = seed_output + smaller[4] + larger[4]
    if available.get(prime) != 2:
        return "wrong seed valuation", None
    del available[prime]

    processed = {prime}
    previous_row = prime**3
    forced_upper = []
    while available:
        row, base = max((base**exponent, base) for base, exponent in available.items())
        if row <= larger[0]:
            break
        if row >= previous_row or base in (smaller[1], larger[1]):
            return "impossible upper order", None
        exponent = available.pop(base)
        forced_upper.append((row, base, exponent))
        processed.add(base)
        previous_row = row
        output = Counter(odd_factors(row + 1))
        if processed.intersection(output):
            return "upward payment in upper tail", None
        available.update(output)

    for donor in (smaller, larger):
        if available.get(donor[1], 0) > donor[2]:
            return "fixed donor valuation exceeded", None

    # At the cutoff through y, the two terminal intervals leave room for only
    # one smaller supplier. It cannot supply the entire row y by itself.
    if available.get(larger[1], 0) == 0:
        return "no second supplier to larger donor", None

    forced_bases = set(available) - {smaller[1], larger[1]}
    if any(base**available[base] >= prime**3 for base in forced_bases):
        return "forced lower row reaches seed", None

    seed_cost = dyadic_cost(prime**3)
    minimum_cost = seed_cost + smaller[3] + larger[3]
    minimum_cost += sum(dyadic_cost(row) for row, _, _ in forced_upper)
    minimum_cost += len(forced_bases)
    if minimum_cost > budget:
        return "dyadic budget", None

    abundance_bound = Fraction(prime**3 + 1, prime**3)
    abundance_bound *= Fraction(smaller[0] + 1, smaller[0])
    abundance_bound *= Fraction(larger[0] + 1, larger[0])
    for row, _, _ in forced_upper:
        abundance_bound *= Fraction(row + 1, row)
    for base in forced_bases:
        minimum_row = base ** available[base]
        abundance_bound *= Fraction(minimum_row + 1, minimum_row)
    abundance_bound *= Fraction(4, 3) ** (budget - minimum_cost)
    odd_target = Fraction(2 * (prime - 1), prime)
    if abundance_bound < odd_target:
        return "abundance upper bound", None

    fixed_cost = seed_cost + smaller[3] + larger[3]
    fixed_cost += sum(dyadic_cost(row) for row, _, _ in forced_upper)
    if check_lower_closure and not lower_closure_exists(
        prime,
        smaller,
        larger,
        available,
        forced_upper,
        fixed_cost,
        budget,
    ):
        return "finite lower closure", None

    certificate = {
        "minimum_cost": minimum_cost,
        "forced_upper": tuple(forced_upper),
        "forced_lower_bases": tuple(sorted(forced_bases)),
        "available": tuple(sorted(available.items())),
    }
    return None, certificate


def lower_closure_exists(
    prime,
    smaller,
    larger,
    initial_demands,
    forced_upper,
    fixed_cost,
    budget,
):
    """Search the remaining at-most-`budget` rows below the larger donor.

    Every row belongs to this closure. Otherwise the complement of the rows
    reachable from the binary-seeded prime has no incoming odd supply. Its
    exact integer cut abundance would then be at least two, while the full odd
    abundance is strictly below two.
    """
    fixed_exponents = {smaller[1]: smaller[2], larger[1]: larger[2]}
    forbidden_receivers = {prime, *(base for _, base, _ in forced_upper)}
    row_limit = larger[0]
    memo = set()

    def search(demands, chosen, cost):
        state = (tuple(sorted(demands.items())), tuple(sorted(chosen.items())), cost)
        if state in memo:
            return False
        memo.add(state)

        if cost > budget or forbidden_receivers.intersection(demands):
            return False
        if any(
            demands.get(base, 0) > exponent
            for base, exponent in fixed_exponents.items()
        ):
            return False
        if any(demands.get(base, 0) > exponent for base, exponent in chosen.items()):
            return False

        unresolved = [
            base
            for base in demands
            if base not in fixed_exponents and base not in chosen
        ]
        if not unresolved:
            return (
                all(
                    demands.get(base, 0) == exponent
                    for base, exponent in fixed_exponents.items()
                )
                and all(
                    demands.get(base, 0) == exponent
                    for base, exponent in chosen.items()
                )
            )

        candidate_sets = []
        for base in unresolved:
            lower = demands[base]
            candidates = []
            exponent = lower
            while base**exponent <= row_limit:
                row = base**exponent
                row_cost = dyadic_cost(row)
                if cost + row_cost <= budget:
                    candidates.append((exponent, row, row_cost))
                exponent += 1
            if not candidates:
                return False
            candidate_sets.append((len(candidates), base, candidates))

        _, base, candidates = min(candidate_sets)
        for exponent, row, row_cost in candidates:
            output = Counter(odd_factors(row + 1))
            if forbidden_receivers.intersection(output):
                continue
            next_demands = demands + output
            next_chosen = dict(chosen)
            next_chosen[base] = exponent
            if search(next_demands, next_chosen, cost + row_cost):
                return True
        return False

    return search(Counter(initial_demands), {}, fixed_cost)


def replay(prime, expected_suppliers=None):
    exponent = (prime - 1).bit_length() - 1
    assert prime == 2**exponent + 1
    budget = exponent + 1
    donors = supplier_rows(prime)
    if expected_suppliers is not None:
        assert len(donors) == expected_suppliers

    seed_output = Counter(odd_factors(prime**3 + 1))
    reasons = Counter()
    survivors = []
    distinct_pairs = 0
    replayed_pairs = 0
    for smaller, larger in combinations(donors, 2):
        if smaller[1] == larger[1]:
            continue
        distinct_pairs += 1

        # Unless the larger base is already supplied by a fixed successor, an
        # upper row must be forced before the full replay can possibly help it.
        direct_supply = larger[1] in smaller[4] or larger[1] in seed_output
        if not direct_supply and not could_force_upper_row(
            smaller, larger, seed_output, prime
        ):
            reasons["no second supplier to larger donor"] += 1
            continue

        replayed_pairs += 1
        reason, certificate = replay_pair(prime, smaller, larger, seed_output, budget)
        if reason is None:
            survivors.append((smaller[:4], larger[:4], certificate))
        else:
            reasons[reason] += 1

    assert sum(reasons.values()) + len(survivors) == distinct_pairs
    return {
        "prime": prime,
        "budget": budget,
        "donors": len(donors),
        "pairs": distinct_pairs,
        "replayed": replayed_pairs,
        "reasons": dict(sorted(reasons.items())),
        "survivors": survivors,
    }


if __name__ == "__main__":
    expected = {3: 3, 5: 7, 17: 39, 257: 4207}
    expected_replays = {3: 0, 5: 3, 17: 24, 257: 303}
    expected_rejections = {
        3: {"no second supplier to larger donor": 3},
        5: {
            "impossible upper order": 2,
            "no second supplier to larger donor": 19,
        },
        17: {
            "dyadic budget": 3,
            "impossible upper order": 20,
            "no second supplier to larger donor": 718,
        },
        257: {
            "abundance upper bound": 14,
            "dyadic budget": 13,
            "impossible upper order": 111,
            "no second supplier to larger donor": 8_847_182,
            "upward payment in upper tail": 1,
        },
    }
    for fermat_prime, donor_count in expected.items():
        result = replay(fermat_prime, donor_count)
        assert result["replayed"] == expected_replays[fermat_prime]
        assert result["reasons"] == expected_rejections[fermat_prime]
        assert not result["survivors"]
        print(
            f"p = {fermat_prime}, donors = {result['donors']}, "
            f"pairs = {result['pairs']}, replayed = {result['replayed']}, "
            f"rejections = {result['reasons']}, "
            f"survivors = {len(result['survivors'])}"
        )
        for survivor in result["survivors"]:
            print(f"  {survivor}")
