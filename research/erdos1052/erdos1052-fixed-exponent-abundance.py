"""Exhaust fixed binary exponents by exact abundance and denominator bounds."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import gcd, lcm, prod

from sympy import factorint, isprime


EXPECTED = {a: () for a in (*range(1, 16), 17, 19, 21)}
EXPECTED.update({1: (6, 90), 2: (60,), 6: (87360,)})
WALL_NUMBER = 146361946186458562560000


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


@cache
def permissible_offsets(base, saturated):
    """Allowed exponent residues for the small saturated odd primes."""
    period = lcm(2, *(prime - 1 for prime in saturated))
    allowed = tuple(
        exponent for exponent in range(period)
        if all(pow(base, exponent, prime) != prime - 1 for prime in saturated)
    )
    return period, allowed


def compulsory_options(base, exponent, minimum, saturated):
    row = base**exponent
    while row < minimum:
        row *= base
        exponent += 1
    period, residues = permissible_offsets(base, saturated)
    options = {}
    for parity in (0, 1):
        offset = min(
            ((residue - exponent) % period for residue in residues if residue % 2 == parity),
            default=None,
        )
        if offset is not None:
            eligible = row * base**offset
            cost = dyadic_cost(eligible)
            options[cost] = max(options.get(cost, 0), abundance(eligible))
    return options


def passes_small_primary_sieve(value):
    for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if value % prime == 0:
            while value % prime == 0:
                value //= prime
            return value == 1
    return True


def optional_products(budget, minimum, unavailable, forbidden):
    """Upper bound for all optional rows, grouped by minimum dyadic cost."""
    prefixes = []
    for residue in (1, 3):
        factors = [Fraction(1)]
        row = minimum + (residue - minimum) % 4
        while len(factors) <= budget:
            if (
                gcd(row, unavailable) == 1
                and gcd(row + 1, forbidden) == 1
                and passes_small_primary_sieve(row)
            ):
                factors.append(factors[-1] * abundance(row))
            row += 4
        prefixes.append(factors)
    ones, twos = prefixes
    return [
        max(ones[cost - 2 * count] * twos[count] for count in range(cost // 2 + 1))
        for cost in range(budget + 1)
    ]


def upper_bound(required, budget, minimum, saturated, unavailable, forbidden):
    """Upper bound when all remaining odd rows are at least minimum."""
    states = {0: Fraction(1)}
    for base, exponent in required:
        options = compulsory_options(base, exponent, minimum, saturated)
        updated = {}
        for used, bound in states.items():
            for next_cost, factor in options.items():
                total = used + next_cost
                if total <= budget:
                    updated[total] = max(updated.get(total, 0), bound * factor)
        states = updated
        if not states:
            return Fraction(0)

    optional = optional_products(budget, minimum, unavailable, forbidden)
    return max(bound * optional[budget - used] for used, bound in states.items())


def last_possible_row(residual, bound, minimum):
    """Find the last odd row allowed by the monotone upper bound."""
    lower = (minimum - 1) // 2
    upper = lower + 1
    while bound(2 * upper + 1) >= residual:
        upper *= 2
    while upper - lower > 1:
        middle = (upper + lower) // 2
        if bound(2 * middle + 1) >= residual:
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


def enumerate_unitary_perfect_numbers(binary_exponent, fixed=(), absent=(), minima=None):
    binary_row = 2**binary_exponent
    minima = {} if minima is None else dict(minima)
    fixed_factors = [certified_factors(row) for row in fixed]
    if any(len(factors) != 1 or factors[0][0] == 2 for factors in fixed_factors):
        raise ValueError("Fixed rows must be odd prime powers")
    fixed_bases = {factors[0][0] for factors in fixed_factors}
    if len(fixed_bases) != len(fixed) or (fixed_bases | set(absent)) & minima.keys():
        raise ValueError("Fixed, absent and lower-bounded bases must be disjoint")
    if fixed_bases.intersection(absent):
        raise ValueError("A fixed base cannot also be absent")
    solutions = []
    visited = 0

    def search(residual, budget, previous, bases, rows):
        nonlocal visited
        visited += 1
        if residual == 1:
            if budget == 0 and minima.keys() <= bases:
                solutions.append(binary_row * prod(fixed) * prod(rows))
            return
        if budget == 0 or any(residual.denominator % base == 0 for base in bases):
            return

        exponents = dict(certified_factors(residual.denominator))
        for base, minimum_exponent in minima.items():
            if base not in bases:
                exponents[base] = max(exponents.get(base, 0), minimum_exponent)
        required = tuple(sorted(exponents.items()))
        if len(required) > budget:
            return
        # A single factor cannot exceed what the remaining product needs.
        minimum = max(previous + 2, (residual.numerator - 1) // (
            residual.numerator - residual.denominator
        )) | 1
        saturated = tuple(sorted(base for base in bases if residual.numerator % base))
        forbidden = prod(saturated)
        unavailable = prod(bases) * prod(exponents)
        small_saturated = tuple(base for base in saturated if base <= 13)

        def bound(lower):
            return upper_bound(required, budget, lower, small_saturated, unavailable, forbidden)

        if bound(minimum) < residual:
            return
        maximum = last_possible_row(residual, bound, minimum)

        for row, base in candidate_rows(required, budget, minimum, maximum):
            if gcd(row + 1, forbidden) != 1:
                continue
            cost = dyadic_cost(row)
            if cost > budget or (len(required) == budget and cost > 1):
                continue
            if base is None:
                if not passes_small_primary_sieve(row):
                    continue
                factors = certified_factors(row)
                if len(factors) != 1:
                    continue
                base = factors[0][0]
            if base in bases:
                continue
            if base in exponents:
                if row < base**exponents[base]:
                    continue
            elif len(required) > budget - cost:
                continue
            search(
                residual / abundance(row), budget - cost, row,
                bases | {base}, (*rows, row),
            )

    residual = Fraction(2 * binary_row, binary_row + 1) / prod(map(abundance, fixed))
    budget = binary_exponent + 1 - sum(map(dyadic_cost, fixed))
    search(residual, budget, 1, fixed_bases | set(absent), ())
    return tuple(sorted(solutions)), visited


def verify_stratified():
    cases = [
        (a, label, arguments, ())
        for a in (18, 20, 22)
        for label, arguments in (
            ("3 absent", {"absent": (3,)}),
            ("3 repeated", {"minima": {3: 2}}),
        )
    ]
    cases.extend((
        (20, "3 simple, 5 absent", {"fixed": (3,), "absent": (5,)}, ()),
        (18, "3 simple, 5 repeated", {"fixed": (3,), "minima": {5: 2}}, (WALL_NUMBER,)),
        (18, "3 and 5 simple, 7 absent", {"fixed": (3, 5), "absent": (7,)}, ()),
        (18, "3 and 5 simple, 7 repeated", {"fixed": (3, 5), "minima": {7: 2}}, ()),
        (18, "3, 5 and 7 simple, 13 repeated", {"fixed": (3, 5, 7), "minima": {13: 2}}, ()),
    ))
    for exponent, label, arguments, expected in cases:
        solutions, visited = enumerate_unitary_perfect_numbers(exponent, **arguments)
        if solutions != expected:
            raise AssertionError((exponent, label, solutions))
        print(f"a={exponent}, {label}: {visited} states, solutions={solutions}", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("exponents", nargs="*", type=int, choices=sorted(EXPECTED))
    parser.add_argument("--stratified", action="store_true", help="check the partial cases at 18, 20 and 22")
    arguments = parser.parse_args()
    if arguments.stratified:
        verify_stratified()
        raise SystemExit
    for exponent in arguments.exponents or EXPECTED:
        solutions, visited = enumerate_unitary_perfect_numbers(exponent)
        if solutions != EXPECTED[exponent]:
            raise AssertionError((exponent, solutions))
        print(f"a={exponent}: {visited} states, solutions={solutions}", flush=True)
