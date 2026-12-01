#!/usr/bin/env python3
"""Replay the cancellation of the leading p-power in scaled resultants."""

from fractions import Fraction
from math import isqrt, prod


def determinant(matrix):
    value = Fraction(1)
    for index in range(len(matrix)):
        pivot_row = next(
            (row for row in range(index, len(matrix)) if matrix[row][index]), None
        )
        if pivot_row is None:
            return 0
        if pivot_row != index:
            matrix[pivot_row], matrix[index] = matrix[index], matrix[pivot_row]
            value = -value
        pivot = matrix[index][index]
        value *= pivot
        for row in range(index + 1, len(matrix)):
            factor = matrix[row][index] / pivot
            for column in range(index + 1, len(matrix)):
                matrix[row][column] -= factor * matrix[index][column]
    return value


def scaled_resultant(source_power, scale, polynomial):
    # Multiplication by F in the quotient by X^scale + 1/source_power.
    multiplication = [[Fraction(0) for _ in range(scale)] for _ in range(scale)]
    for column in range(scale):
        for degree, coefficient in polynomial.items():
            power, row = divmod(degree + column, scale)
            multiplication[row][column] += coefficient * Fraction(-1, source_power)**power
    value = determinant(multiplication) * source_power**max(polynomial)
    assert value.denominator == 1
    return value.numerator


def multiply_subsets(left, right):
    terms = {}
    for first, a in left.items():
        for second, b in right.items():
            key = first | second
            assert key not in terms
            terms[key] = a * b
    return terms


def expand(source, rows, base):
    cost, transfers, children = rows[base]
    assert base > 2 and all(base % d for d in range(2, isqrt(base) + 1))
    odd_output = prod(prime**count for prime, count in transfers)
    assert base + 1 == 2**cost * odd_output * prod(children)
    other_output = prod(prime**count for prime, count in transfers if prime != source)
    returns = {base: count for prime, count in transfers if prime == source}
    starting_marks = frozenset(returns)
    terms = {starting_marks: 2**cost * other_output}
    for child in children:
        child_terms, child_cost, child_other, child_returns = expand(source, rows, child)
        terms = multiply_subsets(terms, child_terms)
        cost += child_cost
        other_output *= child_other
        assert not returns.keys() & child_returns.keys()
        returns.update(child_returns)
    empty = frozenset()
    terms[empty] = terms.get(empty, 0) - 1
    return terms, cost, other_output, returns


def check_circular_gap(source, exponent, scale, trees, product_of_roots):
    terms = {frozenset(): 1}
    grades = {}
    returns = {}
    coefficients = {}
    for _, tree_terms, _, _, tree_returns in trees:
        terms = multiply_subsets(terms, tree_terms)
        returns.update(tree_returns)
    for subset, coefficient in terms.items():
        degree = sum(returns[site] for site in subset)
        coefficients[degree] = coefficients.get(degree, 0) + coefficient
    for degree, coefficient in coefficients.items():
        if not coefficient:
            continue
        removed = 0
        while coefficient % source == 0:
            coefficient //= source
            removed += 1
        grades[degree] = (degree + removed, coefficient)

    residues = sorted({scale * grade % exponent for grade, _ in grades.values()})
    assert residues[0] == 0 and grades[0][0] == 0
    gaps = [(right - left, right) for left, right in zip(residues, residues[1:] + [exponent])]
    gap, after = max(gaps)
    polynomial = {}
    lifted = []
    for grade, coefficient in grades.values():
        shift, residue = divmod(scale * grade, exponent)
        if residue >= after:
            shift += 1
            residue -= exponent
        lifted.append(residue)
        polynomial[shift] = polynomial.get(shift, 0) + coefficient * source**grade

    assert max(lifted) - min(lifted) == exponent - gap
    assert sum(polynomial.values()) == product_of_roots
    result = abs(scaled_resultant(source**exponent, scale, polynomial))
    assert result % 2 == 1
    while result % source == 0:
        result //= source
    assert result % product_of_roots == 0
    norm = sum(abs(coefficient) for _, coefficient in grades.values())
    assert result <= norm**scale * source**(exponent - gap)


def check_layer(source, exponent, roots, rows, direct=1):
    source_power = source**exponent
    product_of_roots = prod(roots)
    assert source_power + 1 == 2 * direct * product_of_roots
    trees = [(root, *expand(source, rows, root)) for root in roots]
    returned = sum(sum(returns.values()) for _, _, _, _, returns in trees)
    total_cost = sum(cost for _, _, cost, _, _ in trees)
    for scale in range(1, 10):
        total_range = 0
        for root, terms, cost, other_output, returns in trees:
            shifts = {base: round(Fraction(scale * count, exponent))
                      for base, count in returns.items()}
            deltas = []
            polynomial = {}
            for subset, coefficient in terms.items():
                degree = sum(shifts[base] for base in subset)
                exponent_sum = sum(returns[base] for base in subset)
                polynomial[degree] = polynomial.get(degree, 0) + coefficient * source**exponent_sum
                deltas.append(scale * exponent_sum - exponent * degree)
            assert sum(polynomial.values()) == root
            result = abs(scaled_resultant(source_power, scale, polynomial))
            assert result % 2 == 1 and result % root == 0
            p_free = result
            while p_free % source == 0:
                p_free //= source
            span = max(deltas) - min(deltas)
            assert p_free % root == 0
            assert p_free <= (3**cost * other_output)**scale * source**span
            total_range += span

        check_circular_gap(source, exponent, scale, trees, product_of_roots)

        # Exact form of (1) with the monomial range, raised to the scale.
        assert source**(scale * returned) <= (
            product_of_roots**(scale - 1) * 3**(scale * total_cost) * source**total_range
        )
    print(f"{source}^{exponent}, {returned} returned: p-free resultants verified at scales 1–9")


if __name__ == "__main__":
    check_layer(3, 8, (17, 193), {
        17: (1, ((3, 2),), ()),
        193: (1, (), (97,)),
        97: (1, ((7, 2),), ()),
    })
    check_layer(7, 4, (1201,), {
        1201: (1, (), (601,)),
        601: (1, ((7, 1),), (43,)),
        43: (2, (), (11,)),
        11: (2, (), (3,)),
        3: (2, (), ()),
    })
    check_layer(7, 8, (169553,), {
        169553: (1, ((3, 1), (7, 1), (11, 1), (367, 1)), ()),
    }, direct=17)
