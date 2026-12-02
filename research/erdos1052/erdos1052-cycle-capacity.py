#!/usr/bin/env python3
"""Replay capacity profiles, pure-cycle residues and size cuts."""

from fractions import Fraction
from itertools import accumulate, combinations
from math import gcd, prod
from operator import mul


def receiving_factor(value, receiver):
    factor = 1
    while value % receiver == 0:
        value //= receiver
        factor *= receiver
    return factor


def inspect_group(origin, receiver, rows):
    targets = {row: receiving_factor(row + 1, receiver) for row in rows}
    multipliers = {row: (row + 1) // prod(children) for row, children in rows.items()}
    assert all(multipliers[row] * prod(children) == row + 1 for row, children in rows.items())
    assert all(multipliers[row] % 2 == 0 for row in rows)

    def zero(row):
        if targets[row] > 1:
            return -1
        return multipliers[row] * prod(zero(child) for child in rows[row]) - 1

    def first_paths(row):
        if targets[row] > 1:
            yield multipliers[row], targets[row]
        else:
            for child in rows[row]:
                for actual, selected in first_paths(child):
                    yield multipliers[row] * actual, selected

    actual_paths, selected_paths = zip(*first_paths(origin))
    return zero(origin), gcd(*actual_paths), gcd(*selected_paths), tuple(
        factor for factor in targets.values() if factor > 1
    )


def best_bottlenecks(edges):
    prefixes = [list(accumulate(sorted(factors, reverse=True), mul, initial=1)) for factors in edges]
    profile = prefixes[0]
    for next_prefix in prefixes[1:]:
        profile = [max(min(profile[total - used], next_prefix[used])
                       for used in range(len(next_prefix)) if 0 <= total - used < len(profile))
                   for total in range(len(profile) + len(next_prefix) - 1)]
    return profile


def brute_bottlenecks(edges):
    suppliers = [(edge, factor) for edge, factors in enumerate(edges) for factor in factors]
    profile = []
    for count in range(len(suppliers) + 1):
        capacities = []
        for selected in combinations(suppliers, count):
            capacity = [1] * len(edges)
            for edge, factor in selected:
                capacity[edge] *= factor
            capacities.append(min(capacity))
        profile.append(max(capacities))
    return profile


def check_cycle(groups, expected_input, expected_profile, expected_least):
    constants, path_gcds, selected_gcds, edges = zip(*(inspect_group(*group) for group in groups))
    origins = tuple(group[0] for group in groups)
    transfer = prod(prod(factors) for factors in edges)
    incoming, remainder = divmod(prod(origins), transfer)
    assert remainder == 0 and incoming == expected_input
    assert best_bottlenecks(edges) == brute_bottlenecks(edges) == expected_profile

    structural_modulus = prod(path_gcds)
    selected_modulus = prod(selected_gcds)
    assert structural_modulus % selected_modulus == 0 and transfer % selected_modulus == 0
    boundary = prod(origins) - prod(origin - constant for origin, constant in zip(origins, constants))
    assert boundary % selected_modulus == 0 and boundary % 2 == 1
    quotient = structural_modulus // selected_modulus
    assert quotient % 2 == 0 and quotient & (quotient - 1) == 0
    delta = transfer // selected_modulus
    assert (boundary // selected_modulus - incoming * delta) % quotient == 0
    residue = incoming * delta % quotient
    least = min(residue, quotient - residue)
    assert least == expected_least
    excess = prod(1 + Fraction(abs(constant), origin) for origin, constant in zip(origins, constants)) - 1
    assert Fraction(least, incoming * delta) <= Fraction(abs(boundary), prod(origins)) <= excess
    assert max(origins) * least <= 4 * len(origins) * incoming**2 * delta
    print(f"Origins {origins}: retained bottlenecks {expected_profile}, least signed representative {least}")


def check_size_cuts(powers, expected):
    rows = {p**e: (p, e) for p, e in powers}
    assert len({p for p, _ in powers}) == len(rows) == len(powers)
    external = {}
    for row, (base, exponent) in rows.items():
        supplied = prod(receiving_factor(source + 1, base) for source in rows)
        external[row], remainder = divmod(row, supplied)
        assert remainder == 0
        if exponent == 1:
            assert external[row] == 1
    spans = [max((Fraction(target, source) for target, (base, exponent) in rows.items()
                  if target > source and exponent > 1 and (source + 1) % base == 0), default=Fraction(1))
             for source in rows]
    ascending = sum(span > 1 for span in spans)
    for cutoff in sorted(rows):
        tail = [row for row in rows if row >= cutoff]
        cross = prod(receiving_factor(source + 1, rows[target][0])
                     for target in tail for source in rows if source < cutoff)
        incoming = prod(external[row] for row in tail) * cross
        abundance_numerator = incoming * Fraction(prod(row + 1 for row in tail), prod(tail))
        assert abundance_numerator.denominator == 1
        modulus = prod((row + 1) & -(row + 1) for row in tail)
        assert abundance_numerator % modulus == 0
        delta = (-incoming) % modulus
        assert delta > 0 and abundance_numerator - incoming >= delta
        assert cutoff * delta < len(tail) * (incoming + delta)
        if cutoff in expected:
            assert cross == expected[cutoff]
    coarse_base = 2 * len(rows) * prod(external.values())
    assert max(rows) < coarse_base ** (2**ascending)
    assert max(rows) <= (coarse_base * prod(spans)) ** 2
    print(f"Rows {tuple(sorted(rows))}: size cuts checked, {ascending} ascending suppliers")


if __name__ == "__main__":
    check_cycle(((25, 7, {25: (13,), 13: ()}), (49, 5, {49: ()})), 7, [1, 1, 7], 1)
    check_cycle(((3**9, 19, {3**9: (7, 37), 7: (), 37: ()}),
                 (19**4, 3, {19**4: (17, 3833), 17: (), 3833: (71,), 71: ()})),
                3249, [1, 1, 19, 27, 243, 361], 7)
    check_size_cuts(((5, 2), (7, 2), (13, 1)), {25: 7, 49: 7})
    check_size_cuts(((3, 9), (19, 4), (7, 1), (17, 1), (37, 1), (71, 1), (3833, 1)),
                    {3**9: 3**7 * 19, 19**4: 19**2})
    check_size_cuts(((5, 4), (79, 1), (157, 1), (313, 1)), {625: 5})
