"""Replay the effective abundance bound for zero to two path exceptions."""

from fractions import Fraction
from functools import cache
from math import ceil, isqrt


@cache
def is_prime(value):
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    return all(value % divisor for divisor in range(3, isqrt(value) + 1, 2))


@cache
def prime_powers(horizon):
    values = []
    for prime in range(3, horizon + 1, 2):
        if not is_prime(prime):
            continue
        power = prime
        while power <= horizon:
            values.append((power, prime))
            power *= prime
    return values


def possible_entries(lower, horizon, last_path_prime, exceptions_left):
    if not exceptions_left and last_path_prime is not None:
        modulus = 2 * last_path_prime
        first = lower + ((-1 - lower) % modulus or modulus)
        for value in range(first, horizon + 1, modulus):
            if is_prime(value):
                yield value, value
        return
    for value, prime in prime_powers(horizon):
        if value > lower:
            yield value, prime


def certificate(exceptions):
    tail_constant = exceptions + 2
    stack = [(2, frozenset(), Fraction(1), None, exceptions)]
    maximum = Fraction(0)
    prefixes = 0
    largest_horizon = 0
    while stack:
        lower, bases, abundance, last_path_prime, exceptions_left = stack.pop()
        horizon = ceil(2 * tail_constant / (1 - abundance / 2)) + 1
        largest_horizon = max(largest_horizon, horizon)
        cutoff_bound = abundance / (1 - Fraction(tail_constant, horizon))
        assert cutoff_bound < 2
        maximum = max(maximum, cutoff_bound)
        prefixes += 1

        for value, base in possible_entries(
            lower, horizon, last_path_prime, exceptions_left
        ):
            if base in bases:
                continue
            updated = abundance * Fraction(value + 1, value)
            if updated >= 2:
                continue
            used = bases | {base}
            if exceptions_left:
                stack.append(
                    (value, used, updated, last_path_prime, exceptions_left - 1)
                )
            extends_path = last_path_prime is None or (value + 1) % last_path_prime == 0
            if value == base and extends_path:
                stack.append((value, used, updated, value, exceptions_left))

    binary_bound = maximum / (2 - maximum)
    exponent = 0
    while 2 ** (exponent + 1) <= binary_bound:
        exponent += 1
    return prefixes, largest_horizon, maximum, exponent


if __name__ == "__main__":
    expected = (
        (7, 27, Fraction(864, 475), 3),
        (114, 643, Fraction(30864, 15505), 7),
        (3347, 1149251174, Fraction(4193470944640253952, 2096735479617871939), 28),
    )
    for exceptions, target in enumerate(expected):
        result = certificate(exceptions)
        assert result == target, (exceptions, result, target)
        prefixes, horizon, abundance, exponent = result
        print(
            f"{exceptions} exceptions, {prefixes} prefixes, largest horizon {horizon}, "
            f"abundance <= {abundance}, a <= {exponent}"
        )
