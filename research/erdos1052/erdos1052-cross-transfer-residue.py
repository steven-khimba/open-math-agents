#!/usr/bin/env python3
"""Check residue, frontier and input identities on exact local cycles."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod
from typing import NamedTuple


class ResidueCheck(NamedTuple):
    signed: int
    least: int
    stronger_least: int
    modulus: int
    nested: int
    charge: Fraction
    branch_product: Fraction
    remaining: Fraction
    abundance: Fraction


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


def check_selection(source, direct, rows, roots, selected):
    leading = {}
    constant = {}
    multipliers = {}
    retained_children = {}

    def retain(row):
        children = [child for child in rows[row] if retain(child)]
        if not (children or row in selected):
            return False
        retained_children[row] = children
        factor = selected.get(row, 1) * prod(children)
        multiplier, remainder = divmod(row + 1, factor)
        assert remainder == 0 and multiplier % 2 == 0
        assert multiplier * factor - 1 == row
        multipliers[row] = multiplier
        leading[row] = multiplier * prod(leading[child] for child in children)
        constant[row] = -1
        if row not in selected:
            constant[row] += multiplier * prod(constant[child] for child in children)
        return True

    retained_roots = [root for root in roots if retain(root)]
    private = []
    first = []
    paths = []

    def find_frontier(row, private_root, path_product):
        path_product *= multipliers[row]
        if row in selected:
            private.append(leading[private_root])
            first.append(row)
            paths.append(path_product * selected[row])
            return
        children = retained_children[row]
        for child in children:
            find_frontier(child, child if len(children) > 1 else private_root, path_product)

    for root in retained_roots:
        find_frontier(root, root, 1)

    outside, remainder = divmod(source, direct * prod(retained_roots))
    assert remainder == 0
    constant_product = prod(constant[root] for root in retained_roots)
    signed_constant = outside * constant_product
    source_modulus = gcd(*(selected[row] for row in first)) or 1
    stronger_modulus = outside * (gcd(*paths) or 1)
    normalised = source // direct
    two_part = 2 ** valuation(source, 2)
    assert (normalised - signed_constant) % stronger_modulus == 0
    assert stronger_modulus % source_modulus == 0
    assert 2 ** valuation(signed_constant, 2) == two_part
    leading_product = prod(leading[root] for root in retained_roots)
    nested = len(selected) - len(private)
    subtree_product = prod(leading[row] for row in first)
    multiplier_charge = Fraction(subtree_product, 2**len(first))
    assert multiplier_charge >= 2**nested
    branch_product = prod((Fraction(a - 1, a) for a in private), start=Fraction(1))
    assert (Fraction(constant_product, leading_product) * multiplier_charge) ** 2 <= branch_product
    remaining = Fraction(normalised, prod(selected.values()))
    abundance = prod(Fraction(row + 1, row) for row in retained_children)
    assert outside * leading_product == remaining * abundance
    least = least_constant(normalised % source_modulus, source_modulus, two_part)
    if stronger_modulus % (2 * two_part) == 0:
        residue = normalised % stronger_modulus
        stronger_least = min(residue, stronger_modulus - residue)
    else:
        odd_part = stronger_modulus // 2 ** valuation(stronger_modulus, 2)
        stronger_least = least_constant(normalised % odd_part, odd_part, two_part)
    assert 0 < least <= stronger_least <= abs(signed_constant)
    charge = multiplier_charge * stronger_least
    assert charge**2 <= (remaining * abundance)**2 * branch_product
    return ResidueCheck(signed_constant, least, stronger_least, stronger_modulus,
                        nested, charge, branch_product, remaining, abundance)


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
            factors = {row: receiver**height for row, height in selected.items()}
            result = check_selection(source, receiver ** valuation(source, receiver), rows, roots, factors)
            assert 2**result.nested * abs(result.signed) < 2 * result.remaining
            print(f"{base}^{exponent} to {receiver}, selected {selected}: c={result.signed}, least={result.least}")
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


def check_mixed_cycle():
    first_source = 3**10 + 1
    second_source = 11**4 + 1
    assert first_source == 2 * 25 * 1181
    assert 1181 + 1 == 2 * 3 * 197 and 197 + 1 == 2 * 9 * 11
    assert second_source == 2 * 7321
    assert 7321 + 1 == 2 * 7 * 523 and 7 + 1 == 8
    assert 523 + 1 == 4 * 131 and 131 + 1 == 4 * 3 * 11
    first_rows = {1181: (197,), 197: ()}
    second_rows = {7321: (7, 523), 7: (), 523: (131,), 131: ()}
    assert all(is_prime(row) for row in first_rows | second_rows)
    first_factors = {1181: 3, 197: 9 * 11}
    second_factors = {131: 3 * 11}
    first = check_selection(first_source, 1, first_rows, (1181,), first_factors)
    second = check_selection(second_source, 1, second_rows, (7321,), second_factors)
    assert (first.signed, first.modulus, first.stronger_least) == (-50, 300, 50)
    assert (second.signed, second.modulus, second.stronger_least) == (-142, 14784, 142)
    assert first.least >= 3 - 1 and second.least >= 11 - 1
    incoming = 3**6 * 11**2
    odd_outgoing = 25
    cost = sum(valuation(value, 2) for value in (
        first_source, second_source, *(row + 1 for row in first_rows | second_rows)
    ))
    omitted_abundance = Fraction(8, 7)
    assert first.remaining * second.remaining == (
        incoming * Fraction(first_source, first_source - 1)
        * Fraction(second_source, second_source - 1)
    )
    budget = Fraction(2**cost * odd_outgoing, 1) / omitted_abundance
    assert first.remaining * first.abundance * second.remaining * second.abundance == budget
    assert (first.charge * second.charge)**2 <= budget**2 * first.branch_product * second.branch_product
    assert budget.denominator == 1 and incoming < budget <= 2**cost * odd_outgoing
    assert budget < 2 * incoming

    pruned = check_selection(first_source, 1, first_rows, (1181,), {1181: 3, 197: 9})
    assert pruned.remaining == 11 * first.remaining
    assert pruned.charge == 11 * first.charge
    assert pruned.remaining * pruned.abundance * second.remaining * second.abundance == 11 * budget
    print(f"3^10 and 11^4: incoming {incoming}, outgoing {odd_outgoing}, residue charges {first.charge} and {second.charge}")


def check_deeper_smaller_mark():
    source = 5**19 + 1
    root = 213029
    rows = {root: (263,), 263: ()}
    assert source == 2 * 3 * 761 * 19609 * root
    assert root + 1 == 2 * 3**4 * 5 * 263 and 263 + 1 == 8 * 3 * 11
    result = check_selection(source, 3, rows, (root,), {root: 3**4 * 5, 263: 3 * 11})
    difference = source // 3 - result.signed
    assert valuation(difference, 3) == 4
    assert difference % (3**4 * 5) == 0
    boundary, _ = check_simultaneous(source, 3, rows, (root,),
                                      {root: {3: 4, 5: 1}, 263: {3: 1, 11: 1}})
    outside = source // (3 * root)
    assert boundary[frozenset({5, 11})] - boundary[frozenset({5})] == -810 * outside
    print("5^19: a first site supplying 3^4 keeps modulus 81 despite the smaller deeper mark")


def check_forced_support(rows, roots, marked, multipliers, paths, allowed, zeroed, expected):
    blocked = {row for row, selection in marked.items() if zeroed.intersection(selection)}
    reachable = {row for row in rows if not paths[row] & blocked}
    sites = {q: [row for row in reachable if q in marked.get(row, {})] for q in allowed}
    if not all(sites.values()):
        assert expected == 0
        return

    forced = set().union(*(paths[locations[0]] for locations in sites.values() if len(locations) == 1))
    required = allowed - frozenset().union(*(marked.get(row, {}) for row in forced))
    assert all(len(sites[q]) >= 2 and not forced.intersection(sites[q]) for q in required)
    children = {row: tuple(child for child in rows[row] if child in reachable) for row in reachable}
    signed = {row: multipliers[row] * (-1)**(len(rows[row]) - len(children[row])) for row in reachable}
    root_sign = (-1)**sum(root not in reachable for root in roots)
    forced_factor = root_sign * prod(signed[row] for row in forced)
    residual_roots = [root for root in roots if root in reachable and root not in forced]
    residual_roots.extend(child for row in forced for child in children[row] if child not in forced)

    def evaluate(row, switched_off):
        if switched_off.intersection(marked.get(row, {})):
            return -1
        return signed[row] * prod(evaluate(child, switched_off) for child in children[row]) - 1

    residual_total = 0
    for count in range(len(required) + 1):
        for omitted in combinations(required, count):
            off = frozenset(omitted)
            value = prod(evaluate(root, off) for root in residual_roots)
            residual_total += (-1)**count * value
    leading_evaluation = prod(evaluate(root, frozenset()) for root in residual_roots)
    proper_face_factor = prod(1 + Fraction(1, prod(q**marked[row][q] - 1 for row in sites[q]))
                              for q in required) - 1
    assert proper_face_factor < 1
    assert abs(residual_total) >= (1 - proper_face_factor) * abs(leading_evaluation)
    assert expected == forced_factor * residual_total != 0


def check_simultaneous(source, direct, rows, roots, marked):
    parents = {child: row for row, children in rows.items() for child in children}
    multipliers = {row: (row + 1) // prod(children) for row, children in rows.items()}
    assert all(multipliers[row] * prod(children) == row + 1 for row, children in rows.items())
    outside = source // (direct * prod(roots))
    assert outside * direct * prod(roots) == source

    def path(row):
        ancestors = {row}
        while row in parents:
            row = parents[row]
            ancestors.add(row)
        return ancestors

    def multiply_terms(factors):
        return [(prod(value for value, _ in terms), frozenset().union(*(seen for _, seen in terms)))
                for terms in product(*factors)]

    def expand(row):
        root_term = [(multipliers[row], frozenset(marked.get(row, {})))]
        factors = [root_term, *(expand(child) for child in rows[row])]
        return [(-1, frozenset()), *multiply_terms(factors)]

    paths = {row: path(row) for row in rows}
    selected_products = {row: prod(q**height for q, height in marked.get(row, {}).items()) for row in rows}
    selected_total = prod(selected_products.values())
    def path_products(targets, allowed_rows, factors=multipliers):
        choices = [[row for row in allowed_rows if q in marked.get(row, {})] for q in targets]
        return [prod(factors[row] for row in set.union(*(paths[v] for v in group)))
                for group in product(*choices)]

    terms = multiply_terms(expand(root) for root in roots)
    assert outside * sum(value for value, _ in terms) == source // direct
    all_targets = sorted({q for selection in marked.values() for q in selection})
    faces = {}
    face_bounds = {}
    boundaries = {}
    moduli = {}
    for count in range(1, len(all_targets) + 1):
        for targets in combinations(all_targets, count):
            target_set = frozenset(targets)
            active = {row: prod(q**height for q, height in selection.items() if q in target_set)
                      for row, selection in marked.items() if target_set.intersection(selection)}
            faces[target_set] = check_selection(source, direct, rows, roots, active).signed
            assert faces[target_set] == outside * sum(value for value, seen in terms if not seen & target_set)
            first = {row for row in active if not (paths[row] - {row}) & active.keys()}
            upper_product = prod(multipliers[row] for row in rows if not paths[row] & first)
            face_bounds[target_set] = outside * 2**len(first) * upper_product
            assert abs(faces[target_set]) <= face_bounds[target_set]

            covered = [value for value, seen in terms if target_set <= seen]
            modulus = gcd(*path_products(target_set, rows))
            assert modulus == gcd(*covered)
            boundary = sum((-1)**(len(face) + 1) * value for face, value in faces.items() if face <= target_set)
            assert boundary == source // direct - outside * sum(covered)
            assert valuation(boundary, 2) == valuation(source, 2)
            assert (source // direct - boundary) % (outside * modulus) == 0
            assert abs(boundary) <= sum(bound for face, bound in face_bounds.items() if face <= target_set)
            if source // direct % selected_total == 0:
                selected_modulus = gcd(*path_products(target_set, rows, selected_products))
                assert selected_total % selected_modulus == 0
                assert abs(boundary) >= selected_modulus and boundary % selected_modulus == 0
            boundaries[target_set] = boundary
            moduli[target_set] = outside * modulus

            if count == 1:
                continue
            for added in targets:
                smaller = target_set - {added}
                slice_terms = [value for value, seen in terms if smaller <= seen and added not in seen]
                difference = boundary - boundaries[smaller]
                assert difference == outside * sum(slice_terms)
                forbidden = {row for row, selection in marked.items() if added in selection}
                avoiding_rows = [row for row in rows if not paths[row] & forbidden]
                restricted = path_products(smaller, avoiding_rows)
                assert bool(slice_terms) == bool(restricted)
                if slice_terms:
                    assert gcd(*restricted) == gcd(*slice_terms)
                    assert difference % (outside * gcd(*restricted)) == 0
                assert difference % moduli[smaller] == 0

    faces[frozenset()] = source // direct
    for still_zero, after in faces.items():
        blocked = {row for row, selection in marked.items() if still_zero.intersection(selection)}
        reachable = {row for row in rows if not paths[row] & blocked}
        for initially_zero, before in faces.items():
            if not still_zero < initially_zero:
                continue
            toggled = initially_zero - still_zero
            switched_rows = {row for row in reachable if toggled.intersection(marked.get(row, {}))}
            if not switched_rows:
                assert before == after
                continue
            first_switched = [row for row in switched_rows if not (paths[row] - {row}) & switched_rows]
            growth = prod(prod(selected_products[row] for row in reachable if first in paths[row]) - 1
                          for first in first_switched)
            factor_product = prod(q**marked[row][q] - 1 for row in switched_rows
                                  for q in toggled.intersection(marked[row]))
            assert growth >= factor_product
            assert abs(after) - outside >= growth * (abs(before) + outside)

    first_marked = [row for row in marked if not (paths[row] - {row}) & marked.keys()]
    all_boundaries_equal = len(set(boundaries.values())) == 1
    all_first_sites_full = all(set(marked[row]) == set(all_targets) for row in first_marked)
    assert all_boundaries_equal == all_first_sites_full

    support_sums = {}
    for value, support in terms:
        support_sums[support] = support_sums.get(support, 0) + value
    all_targets = frozenset(all_targets)
    for zeroed, value in faces.items():
        allowed = all_targets - zeroed
        support_sum = support_sums.get(allowed, 0)
        check_forced_support(rows, roots, marked, multipliers, paths, allowed, zeroed, support_sum)
        if support_sum:
            assert value * support_sum > 0
    nonzero_supports = {support for support, value in support_sums.items() if support and value}
    first_supports = {frozenset(marked[row]) for row in first_marked}
    minimal_nonzero = {support for support in nonzero_supports
                       if not any(other < support for other in nonzero_supports)}
    minimal_first = {support for support in first_supports
                     if not any(other < support for other in first_supports)}
    assert minimal_nonzero == minimal_first
    return boundaries, moduli


def check_face_examples():
    source = 31**2 + 1
    assert source == 2 * 13 * 37
    assert 13 + 1 == 2 * 7 and 37 + 1 == 2 * 19
    boundary, modulus = check_simultaneous(source, 1, {13: (), 37: ()}, (13, 37),
                                           {13: {7: 1}, 37: {19: 1}})
    assert (boundary[frozenset({7, 19})], modulus[frozenset({7, 19})]) == (-102, 1064)
    assert boundary[frozenset({7, 19})] - boundary[frozenset({7})] == -28
    source = 3**10 + 1
    boundary, modulus = check_simultaneous(source, 1, {1181: (197,), 197: ()}, (1181,),
                                           {1181: {3: 1}, 197: {3: 2, 11: 1}})
    assert (boundary[frozenset({3, 11})], modulus[frozenset({3, 11})]) == (-350, 59400)
    assert valuation(modulus[frozenset({3, 11})], 3) == 3
    assert boundary[frozenset({3, 11})] == boundary[frozenset({11})]
    print("31^2 and 3^10: joint face residues, path moduli and changes of target set verified")

    base = 988536977
    roots = (11, 17, 19, 29, 13, 41)
    assert is_prime(base) and all(is_prime(root) for root in roots)
    assert base + 1 == 18 * prod(roots)
    check_simultaneous(base**3 + 1, 1, {root: () for root in roots}, roots,
                       {11: {3: 1}, 17: {3: 2}, 19: {5: 1}, 29: {5: 1}, 13: {7: 1}, 41: {7: 1}})
    print(f"{base}^3: three exact targets with two surviving sites each")


def check_component_polynomial():
    first_origin, second_origin = 3**10, 11**4
    rows = {first_origin: (1181,), 1181: (197,), 197: (),
            second_origin: (7321,), 7321: (7, 523), 7: (), 523: (131,), 131: ()}
    marked = {1181: {3: 1}, 197: {3: 2, 11: 1}, 131: {3: 1, 11: 1}}
    boundary, _ = check_simultaneous(first_origin * second_origin, 1, rows,
                                      (first_origin, second_origin), marked)
    assert boundary[frozenset({3, 11})] == 50193 == 33 * 1521
    print("Mixed component: joint boundary is 50193, a nonzero multiple of the modulus 33")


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
    check_mixed_cycle()
    check_deeper_smaller_mark()
    check_face_examples()
    check_component_polynomial()
    for base, receiver, minimum in ((5, 7, 6), (19, 3, 10), (3, 19, 4)):
        count = count_candidates(base, receiver, minimum, 100_000, 100, 1)
        print(f"{base} to {receiver}, minimum {minimum}: {count} of 100,000 pass the residue test")
