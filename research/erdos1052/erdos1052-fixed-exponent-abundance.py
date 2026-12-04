"""Exhaust fixed binary exponents by exact abundance and denominator bounds."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import prod

from sympy import factorint, isprime


EXPECTED = {a: () for a in (*range(1, 16), 17, 19, 21)}
EXPECTED.update({1: (6, 90), 2: (60,), 6: (87360,)})


@cache
def certified_factors(value):
    factors = tuple((int(base), int(exponent)) for base, exponent in factorint(value).items())
    if prod(base**exponent for base, exponent in factors) != value:
        raise ArithmeticError(f"Incomplete factorisation of {value}")
    if any(base >= 2**64 or not isprime(base) for base, _ in factors):
        raise ArithmeticError(f"Uncertified prime factor of {value}")
    return factors


def dyadic_cost(row):
    successor = row + 1
    return (successor & -successor).bit_length() - 1


def abundance(row):
    return Fraction(row + 1, row)


def first_eligible_power(base, exponent, minimum):
    row = base**exponent
    while row < minimum:
        row *= base
    return row


def upper_bound(required, budget, minimum):
    """Upper bound when all remaining odd rows are at least minimum."""
    states = {0: Fraction(1)}
    for base, exponent in required:
        row = first_eligible_power(base, exponent, minimum)
        cost = dyadic_cost(row)
        options = [(cost, abundance(row))]
        if cost > 1:
            options.append((1, abundance(base * row)))

        updated = {}
        for used, bound in states.items():
            for next_cost, factor in options:
                total = used + next_cost
                if total <= budget:
                    updated[total] = max(updated.get(total, 0), bound * factor)
        states = updated
        if not states:
            return Fraction(0)

    # Use the smallest distinct odd integers even if they are composite
    # or already assigned. Both allowances only increase this bound.
    optional = [Fraction(1)]
    for row in range(minimum, minimum + 2 * budget, 2):
        optional.append(optional[-1] * abundance(row))
    return max(bound * optional[budget - used] for used, bound in states.items())


def last_possible_row(residual, required, budget, minimum):
    """Find the last odd row allowed by the monotone upper bound."""
    lower = (minimum - 1) // 2
    upper = lower + 1
    while upper_bound(required, budget, 2 * upper + 1) >= residual:
        upper *= 2
    while upper - lower > 1:
        middle = (upper + lower) // 2
        if upper_bound(required, budget, 2 * middle + 1) >= residual:
            lower = middle
        else:
            upper = middle
    return 2 * lower + 1


def candidate_rows(required, budget, minimum, maximum):
    if len(required) < budget:
        for row in range(minimum, maximum + 1, 2):
            yield row, None
        return

    # Every remaining row must use one of the compulsory bases.
    for base, exponent in required:
        row = first_eligible_power(base, exponent, minimum)
        while row <= maximum:
            yield row, base
            row *= base


def enumerate_unitary_perfect_numbers(binary_exponent):
    binary_row = 2**binary_exponent
    solutions = []
    visited = 0

    def search(residual, budget, previous, bases, rows):
        nonlocal visited
        visited += 1
        if residual == 1:
            if budget == 0:
                solutions.append(binary_row * prod(rows))
            return
        if budget == 0 or any(residual.denominator % base == 0 for base in bases):
            return

        required = certified_factors(residual.denominator)
        if len(required) > budget:
            return
        # A single factor cannot exceed what the remaining product needs.
        minimum = max(previous + 2, (residual.numerator - 1) // (
            residual.numerator - residual.denominator
        )) | 1
        if upper_bound(required, budget, minimum) < residual:
            return
        maximum = last_possible_row(residual, required, budget, minimum)
        required_exponents = dict(required)

        for row, base in candidate_rows(required, budget, minimum, maximum):
            cost = dyadic_cost(row)
            if cost > budget or (len(required) == budget and cost > 1):
                continue
            if base is None:
                factors = certified_factors(row)
                if len(factors) != 1:
                    continue
                base = factors[0][0]
            if base in bases:
                continue
            if base in required_exponents:
                if row < base**required_exponents[base]:
                    continue
            elif len(required) > budget - cost:
                continue
            search(
                residual / abundance(row), budget - cost, row,
                bases | {base}, (*rows, row),
            )

    search(Fraction(2 * binary_row, binary_row + 1), binary_exponent + 1, 1, set(), ())
    return tuple(sorted(solutions)), visited


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("exponents", nargs="*", type=int, choices=sorted(EXPECTED))
    arguments = parser.parse_args()
    for exponent in arguments.exponents or EXPECTED:
        solutions, visited = enumerate_unitary_perfect_numbers(exponent)
        if solutions != EXPECTED[exponent]:
            raise AssertionError((exponent, solutions))
        print(f"a={exponent}: {visited} states, solutions={solutions}", flush=True)
