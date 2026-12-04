"""Exhaust fixed binary exponents by exact abundance and denominator bounds."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm, prod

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


def small_divisors(factors, limit):
    divisors = [1]
    for base, exponent in sorted(factors.items()):
        previous = divisors
        divisors = previous[:]
        power = base
        for _ in range(exponent):
            if power > limit:
                break
            divisors.extend(value * power for value in previous if value * power <= limit)
            power *= base
    return divisors


def one_or_two_rows(residual, budget, minimum, known_bases, denominator_factors):
    """Solve the remaining abundance exactly when at most two rows can fit."""
    numerator, denominator = residual.numerator, residual.denominator
    difference = numerator - denominator
    row, remainder = divmod(denominator, difference)
    if not remainder and row >= minimum and dyadic_cost(row) == budget:
        yield (row,)
    if budget < 2:
        return

    odd_numerator = numerator >> budget
    factors = dict(denominator_factors)
    remaining = odd_numerator
    for base in known_bases:
        exponent = 0
        while remaining % base == 0:
            exponent += 1
            remaining //= base
        if exponent:
            factors[base] = factors.get(base, 0) + exponent
    if remaining != 1 or numerator != odd_numerator << budget:
        raise ArithmeticError("Residual numerator does not match the prefix")

    odd_product = odd_numerator * denominator
    for divisor in small_divisors(factors, isqrt(odd_product)):
        other = odd_product // divisor
        for first_cost in range(1, budget):
            for first, second in ((divisor, other), (other, divisor)):
                x, remainder = divmod((first << first_cost) + denominator, difference)
                if remainder or x < minimum:
                    continue
                y, remainder = divmod(
                    (second << (budget - first_cost)) + denominator, difference
                )
                if not remainder and y > x:
                    yield x, y


def enumerate_unitary_perfect_numbers(
    binary_exponent, fixed=(), absent=(), minima=None, ordered_fixed=False
):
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

        denominator_factors = certified_factors(residual.denominator)
        exponents = dict(denominator_factors)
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
        minimum_compulsory_cost = sum(
            min(compulsory_options(base, exponent, minimum, small_saturated))
            for base, exponent in required
        )
        if len(required) + budget - minimum_compulsory_cost <= 2:
            for tail in one_or_two_rows(residual, budget, minimum, bases, denominator_factors):
                tail_factors = [certified_factors(row) for row in tail]
                if any(len(factors) != 1 for factors in tail_factors):
                    continue
                tail_exponents = dict(factors[0] for factors in tail_factors)
                if len(tail_exponents) != len(tail) or bases.intersection(tail_exponents):
                    continue
                if any(tail_exponents.get(base, 0) < exponent for base, exponent in required):
                    continue
                solutions.append(binary_row * prod(fixed) * prod(rows) * prod(tail))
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
    previous = max(fixed, default=1) if ordered_fixed else 1
    search(residual, budget, previous, fixed_bases | set(absent), ())
    return tuple(sorted(set(solutions))), visited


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


def a18_next_rows(prefix):
    budget = 19 - sum(map(dyadic_cost, prefix))
    residual = Fraction(2**19, 2**18 + 1) / prod(map(abundance, prefix))

    def ceiling(value, remaining, used, minimum):
        if any(value.denominator % base == 0 for base in used):
            return Fraction(0)
        required = dict(certified_factors(value.denominator))
        required[109] = max(required.get(109, 0), 4)
        saturated = tuple(sorted(base for base in used if value.numerator % base))
        small_saturated = tuple(base for base in saturated if base <= 13)
        return upper_bound(
            tuple(sorted(required.items())), remaining, minimum, small_saturated,
            prod(used) * prod(required), prod(saturated),
        )

    used = {certified_factors(row)[0][0] for row in prefix}
    minimum = max(prefix[-1] + 2, (residual.numerator - 1) // (
        residual.numerator - residual.denominator
    )) | 1
    maximum = last_possible_row(residual, lambda x: ceiling(residual, budget, used, x), minimum)
    assert maximum < 109**4
    saturated = prod(base for base in used if residual.numerator % base)
    candidates = []
    for row in range(minimum, maximum + 1, 2):
        if gcd(row, prod(used)) != 1 or gcd(row + 1, saturated) != 1:
            continue
        factors = certified_factors(row)
        if len(factors) != 1:
            continue
        base, exponent = factors[0]
        # A compulsory 109 row cannot enter below the computed ceiling.
        if base == 109 and exponent < 4:
            continue
        remaining = budget - dyadic_cost(row)
        value = residual / abundance(row)
        if remaining > 0 and value > 1 and ceiling(value, remaining, used | {base}, row + 2) >= value:
            candidates.append(row)
    return maximum, tuple(candidates)


def verify_a18_fifths():
    prefix = (3, 5, 7, 13)
    maximum, candidates = a18_next_rows(prefix)
    expected = (
        67, 73, 121, 127, 151, 157, 163, 193, 211, 241, 271, 277, 283, 313,
        331, 361, 373, 397,
    )
    remaining = (67, 73, 121, 157, 163)
    assert maximum == 421 and candidates == expected, (maximum, candidates)
    print(f"a=18: fifth-row ceiling {maximum}, {len(candidates)} candidates", flush=True)
    for row in candidates:
        if row in remaining:
            continue
        solutions, visited = enumerate_unitary_perfect_numbers(
            18, fixed=(*prefix, row), minima={109: 4}, ordered_fixed=True
        )
        if solutions:
            raise AssertionError((row, solutions))
        print(f"fifth row {row}: excluded in {visited} states", flush=True)
    print(f"Still open: {remaining}", flush=True)


def verify_a18_sixths():
    frontiers = {67: (10501, 211), 73: (4561, 113), 121: (997, 30),
                 157: (673, 22), 163: (661, 15)}
    open_sixths = {157: (193, 241, 277), 163: (193,)}
    for fifth, expected in frontiers.items():
        maximum, sixths = a18_next_rows((3, 5, 7, 13, fifth))
        assert (maximum, len(sixths)) == expected, (fifth, maximum, sixths)
        print(f"fifth row {fifth}: {len(sixths)} sixth-row candidates below {maximum + 1}", flush=True)
        if fifth not in open_sixths:
            continue
        assert set(open_sixths[fifth]) <= set(sixths)
        checked = 0
        for sixth in sixths:
            if sixth in open_sixths[fifth]:
                continue
            solutions, _ = enumerate_unitary_perfect_numbers(
                18, fixed=(3, 5, 7, 13, fifth, sixth), minima={109: 4}, ordered_fixed=True
            )
            if solutions:
                raise AssertionError((fifth, sixth, solutions))
            checked += 1
        print(f"  excluded {checked}; still open: {open_sixths[fifth]}", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("exponents", nargs="*", type=int, choices=sorted(EXPECTED))
    parser.add_argument("--stratified", action="store_true", help="check the partial cases at 18, 20 and 22")
    parser.add_argument("--a18-fifths", action="store_true", help="check the remaining exponent-18 prefix")
    parser.add_argument("--a18-sixths", action="store_true", help="count sixth rows for the five remaining prefixes")
    arguments = parser.parse_args()
    if arguments.a18_sixths:
        verify_a18_sixths()
        raise SystemExit
    if arguments.a18_fifths:
        verify_a18_fifths()
        raise SystemExit
    if arguments.stratified:
        verify_stratified()
        raise SystemExit
    for exponent in arguments.exponents or EXPECTED:
        solutions, visited = enumerate_unitary_perfect_numbers(exponent)
        if solutions != EXPECTED[exponent]:
            raise AssertionError((exponent, solutions))
        print(f"a={exponent}: {visited} states, solutions={solutions}", flush=True)
