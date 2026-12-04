"""Exact abundance bounds from the successor of a compulsory Fermat cube."""

from fractions import Fraction
from math import isqrt, prod


def is_prime(value):
    return value > 1 and all(value % d for d in range(2, isqrt(value) + 1))


def dyadic_cost(row):
    even = row + 1
    return (even & -even).bit_length() - 1


def abundance(row):
    return Fraction(row + 1, row)


def compulsory_options(base, minimum_exponent):
    """Best abundance for each possible dyadic cost at a required base."""
    row = base**minimum_exponent
    if dyadic_cost(row) == 1:
        return [(1, abundance(row))]
    return [
        (dyadic_cost(row), abundance(row)),
        (1, abundance(row * base)),
    ]


def optional_prefix_products(excluded, budget):
    """The first k unassigned odd bases maximise the k-factor upper bound."""
    products = [Fraction(1)]
    base = 3
    while len(products) <= budget:
        if base not in excluded and is_prime(base):
            products.append(products[-1] * abundance(base))
        base += 2
    return products


def odd_abundance_bound(binary_exponent, compulsory_row, successor_factors):
    """Bound when the row exponent is an odd multiple of the stated one."""
    fixed_cost = dyadic_cost(compulsory_row)
    remaining = binary_exponent + 1 - fixed_cost
    assert remaining >= 0
    assert prod(base**exponent for base, exponent in successor_factors.items()) == (
        compulsory_row + 1
    ) >> fixed_cost
    assert all(base % 2 and is_prime(base) for base in successor_factors)

    states = {0: Fraction(1)}
    for base, minimum_exponent in sorted(successor_factors.items()):
        updated = {}
        for used, bound in states.items():
            for cost, factor in compulsory_options(base, minimum_exponent):
                total = used + cost
                if total <= remaining:
                    updated[total] = max(updated.get(total, 0), bound * factor)
        states = updated

    # For this replay the compulsory row is a power of the Fermat prime.
    fermat_prime = 2**binary_exponent + 1
    assert is_prime(fermat_prime) and compulsory_row == fermat_prime**3
    extra = optional_prefix_products({fermat_prime, *successor_factors}, remaining)
    return abundance(compulsory_row) * max(
        (bound * extra[remaining - used] for used, bound in states.items()),
        default=Fraction(0),
    )


if __name__ == "__main__":
    data = {
        1: {7: 1},
        2: {3: 2, 7: 1},
        4: {3: 3, 7: 1, 13: 1},
        8: {3: 2, 7: 1, 13: 1, 43: 1, 241: 1},
        16: {3: 3, 7: 1, 11: 1, 13: 1, 97: 1, 241: 1, 331: 1, 673: 1},
    }
    for binary_exponent, factors in data.items():
        prime = 2**binary_exponent + 1
        bound = odd_abundance_bound(binary_exponent, prime**3, factors)
        target = Fraction(2 * (prime - 1), prime)
        assert bound < target
        print(
            f"a={binary_exponent}, p={prime}: "
            f"odd abundance <= {bound} ({float(bound):.9f}) "
            f"< {target} ({float(target):.9f})"
        )
