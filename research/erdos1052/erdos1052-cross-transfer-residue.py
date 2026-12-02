#!/usr/bin/env python3
"""Check residue, frontier and input identities on exact local cycles."""

from fractions import Fraction
from itertools import combinations
from math import isqrt, prod


def valuation(value, prime):
    value = abs(value)
    assert value > 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def is_prime(value):
    return value > 1 and all(value % div for div in range(2, isqrt(value) + 1))


def least_constant(residue, modulus, two_part):
    parity_modulus = 2 * two_part
    adjustment = (two_part - residue) * pow(modulus, -1, parity_modulus)
    representative = residue + modulus * (adjustment % parity_modulus)
    assert representative % parity_modulus == two_part
    return min(representative, modulus * parity_modulus - representative)


def check_selection(source, receiver, rows, roots, selected):
    leading = {}
    constant = {}
    retained_children = {}

    def retain(row):
        children = [child for child in rows[row] if retain(child)]
        if not (children or row in selected):
            return False
        retained_children[row] = children
        factor = receiver ** selected.get(row, 0) * prod(children)
        multiplier, remainder = divmod(row + 1, factor)
        assert remainder == 0 and multiplier % 2 == 0
        assert multiplier * factor - 1 == row
        leading[row] = multiplier * prod(leading[child] for child in children)
        constant[row] = -1
        if row not in selected:
            constant[row] += multiplier * prod(constant[child] for child in children)
        return True

    retained_roots = [root for root in roots if retain(root)]
    private = []

    def find_frontier(row, private_root):
        if row in selected:
            private.append(leading[private_root])
            return
        children = retained_children[row]
        for child in children:
            find_frontier(child, child if len(children) > 1 else private_root)

    for root in retained_roots:
        find_frontier(root, root)

    outside, remainder = divmod(source, prod(retained_roots))
    assert remainder == 0
    direct = valuation(source, receiver)
    assert valuation(outside, receiver) == direct
    signed_constant = outside // receiver**direct * prod(
        constant[root] for root in retained_roots
    )
    source_modulus = receiver ** min(selected.values())
    assert (source // receiver**direct - signed_constant) % source_modulus == 0
    assert valuation(signed_constant, 2) == valuation(source, 2)
    leading_product = prod(leading[root] for root in retained_roots)
    constant_product = prod(constant[root] for root in retained_roots)
    nested = len(selected) - len(private)
    # This squared product bound implies the exponential factor in (1).
    assert Fraction(constant_product, leading_product) ** 2 <= (
        Fraction(1, 4**nested) * prod(Fraction(a - 1, a) for a in private)
    )
    residual = Fraction(source, receiver ** (direct + sum(selected.values())))
    least = least_constant(source // receiver**direct % source_modulus,
                           source_modulus, 2 ** valuation(source, 2))
    assert 0 < least <= abs(signed_constant)
    assert 2**nested * abs(signed_constant) < 2 * residual
    return signed_constant, least


def check_group(base, exponent, receiver, rows, roots):
    source = base**exponent + 1
    assert is_prime(base) and is_prime(receiver)
    assert all(is_prime(row) and row not in (base, receiver) for row in rows)
    assert source % prod(roots) == 0
    assert all((row + 1) % prod(children) == 0 for row, children in rows.items())
    supplies = {row: valuation(row + 1, receiver) for row in rows}
    supply_sites = [row for row, height in supplies.items() if height > 0]
    for count in range(1, len(supply_sites) + 1):
        for selection in combinations(supply_sites, count):
            selected = {row: supplies[row] for row in selection}
            signed, least = check_selection(source, receiver, rows, roots, selected)
            print(f"{base}^{exponent} to {receiver}, selected {selected}: c={signed}, least={least}")
    transfer = valuation(source, receiver) + sum(supplies.values())
    cost = valuation(source, 2) + sum(valuation(row + 1, 2) for row in rows)
    abundance = Fraction(source, source - 1) * prod(Fraction(row + 1, row) for row in rows)
    assert abundance == Fraction(2**cost * receiver**transfer, source - 1)
    return transfer, cost, abundance, Fraction(source, receiver**transfer)


def check_cycle(p, e, p_rows, p_roots, q, f, q_rows, q_roots, expected_input):
    x, p_cost, p_abundance, p_remainder = check_group(p, e, q, p_rows, p_roots)
    y, q_cost, q_abundance, q_remainder = check_group(q, f, p, q_rows, q_roots)
    incoming = p ** (e - y) * q ** (f - x)
    assert incoming == expected_input
    assert p_remainder * q_remainder == incoming * Fraction(p**e + 1, p**e) * Fraction(q**f + 1, q**f)
    gap = 2 ** (p_cost + q_cost) - incoming
    p_difference = 2**p_cost * q**x - p**e
    q_difference = 2**q_cost * p**y - q**f
    assert p_difference > 0 and q_difference > 0
    assert p_abundance * q_abundance == 1 + Fraction(gap, incoming)
    assert gap == (
        Fraction(p_difference * q ** (f - x), p**y)
        + Fraction(q_difference * p ** (e - y), q**x)
        + Fraction(p_difference * q_difference, p**y * q**x)
    )
    print(f"{p}^{e} and {q}^{f}: incoming {incoming}, gap {gap}")


def count_candidates(base, receiver, minimum, limit, max_residual, nested):
    modulus = receiver**minimum
    odd_exponent_two_part = 2 ** valuation(base + 1, 2)
    count = 0
    for exponent in range(1, limit + 1):
        direct_power = 1
        while pow(base, exponent, direct_power * receiver) + 1 == direct_power * receiver:
            direct_power *= receiver
        residue = (pow(base, exponent, direct_power * modulus) + 1) // direct_power % modulus
        two_part = odd_exponent_two_part if exponent % 2 else 2
        least = least_constant(residue, modulus, two_part)
        if exponent <= 100:
            exact = base**exponent + 1
            assert direct_power == receiver ** valuation(exact, receiver)
            assert two_part == 2 ** valuation(exact, 2)
            assert residue == exact // direct_power % modulus
        count += 2**nested * least < 2 * max_residual
    return count


if __name__ == "__main__":
    check_cycle(5, 2, {13: ()}, (13,), 7, 2, {}, (), 7)
    check_cycle(3, 9, {7: (), 37: ()}, (7, 37), 19, 4,
                {17: (), 3833: (71,), 71: ()}, (17, 3833), 3**2 * 19**2)
    for base, receiver, minimum in ((5, 7, 6), (19, 3, 10), (3, 19, 4)):
        count = count_candidates(base, receiver, minimum, 100_000, 100, 1)
        print(f"{base} to {receiver}, minimum {minimum}: {count} of 100,000 pass the residue test")
