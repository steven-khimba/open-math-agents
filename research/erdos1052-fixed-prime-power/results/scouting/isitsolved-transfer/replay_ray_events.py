#!/usr/bin/env python3
"""Replay exact exclusions for three specified infinite pure-ray templates."""

from fractions import Fraction
from functools import lru_cache
from math import isqrt, prod


MOD5_DEFICIT_CAP = {
    1: Fraction(1),
    2: Fraction(4, 7),
    3: Fraction(1, 7),
    4: Fraction(11, 14),
}


@lru_cache(maxsize=None)
def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % divisor for divisor in range(3, isqrt(n) + 1, 2))


def unread_tail_upper(prime, mark, earliest):
    """Bound the remaining binary deficit in absolute, not rescaled, units."""
    earliest = max(mark + 1, earliest)
    if prime % 3 != 1 or prime % 5 == 0:
        return Fraction(1, 1 << (earliest - 1))

    residue = prime % 5
    bound = Fraction(0)
    for gap_class, multiplier_mod5 in ((1, 2), (3, 3)):
        successor = (multiplier_mod5 * residue - 1) % 5
        if successor == 0:
            continue
        next_mark = earliest + (gap_class - (earliest - mark)) % 4
        option = (1 + MOD5_DEFICIT_CAP[successor]) / (1 << next_mark)
        bound = max(bound, option)
    return bound


def replay(starts, target, forbidden=frozenset(), *, refined, mark_limit=40):
    """Return (states, largest deadline) after exhausting this exact search."""
    if not starts or any(p <= 2 or p in forbidden or not is_prime(p) for p in starts):
        raise ValueError("starts must be allowed odd primes")
    if target <= 0:
        raise ValueError("target must be positive")

    numerator, denominator = target.numerator, target.denominator
    stack = [(starts, (0,) * len(starts), (-1, -1))]
    states = largest_deadline = 0
    while stack:
        primes, marks, (prior_mark, prior_ray) = stack.pop()
        states += 1
        scaled_product = denominator * prod(primes)
        deficit = scaled_product - (numerator << sum(marks))
        # Every infinite ray still has a positive unread deficit.
        if deficit <= 0:
            continue

        cofactors = tuple(scaled_product // p for p in primes)
        tail_ceiling = sum(c << (mark + 1) for c, mark in zip(cofactors, marks))
        deadline = (tail_ceiling // deficit).bit_length() - 1
        if deadline > mark_limit:
            raise RuntimeError(f"incomplete: required mark {deadline} exceeds {mark_limit}")
        largest_deadline = max(largest_deadline, deadline)

        for ray, mark in enumerate(marks):
            first = max(mark + 1, prior_mark + (ray <= prior_ray))
            for next_mark in range(first, deadline + 1):
                gap = next_mark - mark
                if (deficit << gap) <= cofactors[ray]:
                    continue
                successor = (primes[ray] << gap) - 1
                if successor in forbidden or not is_prime(successor):
                    continue

                next_primes = primes[:ray] + (successor,) + primes[ray + 1 :]
                next_marks = marks[:ray] + (next_mark,) + marks[ray + 1 :]
                if refined:
                    lower_product = prod(
                        Fraction(p, 1 << s) - unread_tail_upper(p, s, next_mark + (j <= ray))
                        for j, (p, s) in enumerate(zip(next_primes, next_marks))
                    )
                    if lower_product > target:
                        continue
                stack.append((next_primes, next_marks, (next_mark, ray)))
    return states, largest_deadline


def main():
    templates = (
        ("Wall-core two rays", (3, 7), Fraction(2048, 125), frozenset({5, 79, 157, 313}), (4, 3)),
        ("three-ray template", (607, 223, 3967), Fraction(2**29), frozenset(), (11, 5)),
        ("two-ray stress test", (3, 7), Fraction(8192, 481), frozenset(), (18, 9)),
    )
    for name, starts, target, forbidden, expected in templates:
        plain, plain_deadline = replay(starts, target, forbidden, refined=False)
        refined, refined_deadline = replay(starts, target, forbidden, refined=True)
        if (plain, refined) != expected:
            raise RuntimeError(f"unexpected replay counts for {name}: {(plain, refined)}")
        print(
            f"excluded {name}: {plain} plain -> {refined} refined states "
            f"(largest deadlines {plain_deadline}, {refined_deadline})"
        )


if __name__ == "__main__":
    main()
