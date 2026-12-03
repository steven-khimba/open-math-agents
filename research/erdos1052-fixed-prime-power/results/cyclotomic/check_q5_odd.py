#!/usr/bin/env python3
"""Check abundance bounds for odd a and v2(e)=1 at the core 5^e."""

from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt, prod

CUTOFF = 10**6


@lru_cache(maxsize=None)
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def chain_bound(p):
    return Q(p + 1, p - 1)


def successor(p, lower_multiplier):
    multiplier = lower_multiplier
    while not prime(multiplier * p - 1):
        multiplier += 6
    return multiplier * p - 1, multiplier


def refined_chain_bound(p, depth):
    if depth == 0:
        return chain_bound(p)
    first, multiplier = successor(p, 2)
    second, _ = successor(p, multiplier + 6)
    return Q(p + 1, p) * max(
        refined_chain_bound(first, depth - 1),
        chain_bound(second),
    )


def check_inherited_collisions():
    witnesses = {3: (17,), 4: (29423041, 11), 5: (641,), 6: (769, 11), 7: (257,)}
    for t, path in witnesses.items():
        assert (pow(5, 2**t, path[0]) + 1) % path[0] == 0
        assert all(prime(p) and p not in (2, 3, 5) for p in path)
        assert all((p + 1) % r == 0 for p, r in zip(path, path[1:]))
        assert (path[-1] + 1) % 3 == 0
    print("Inherited core collisions verified for 3 <= v2(e) <= 7.")



def check_binary_collisions():
    witnesses = {2: (17,), 3: (257, 43, 11), 4: (65537,), 5: (641, 107)}
    for t, path in witnesses.items():
        assert pow(2, 2**t, path[0]) == path[0] - 1
        assert all(prime(p) and p not in (2, 3, 5) for p in path)
        assert all((p + 1) % r == 0 for p, r in zip(path, path[1:]))
        assert (path[-1] + 1) % 9 == 0 or (
            (path[0] + 1) % 3 == 0 and path[0] != path[-1] and (path[-1] + 1) % 3 == 0
        )
    print("Binary seed collisions verified for 2 <= v2(a) <= 5.")



def ordinary_factors(n):
    for d in (2, 5):
        while n % d == 0:
            n //= d
    divisor = 3
    while divisor <= isqrt(n):
        while n % divisor == 0:
            yield divisor
            n //= divisor
        divisor += 2
    if n > 1:
        yield n


def exceptional_support(s):
    seen = {7, 13}
    pending = [s]
    while pending:
        p = pending.pop()
        if p in seen or (p % 3 == 2 and p != s):
            return None
        seen.add(p)
        pending.extend(ordinary_factors(p + 1))
    return seen


def check_special_suppliers(base):
    surviving = []
    for s in range(11, 257, 6):
        if not prime(s):
            continue
        support = exceptional_support(s)
        if support is None:
            continue
        first, multiplier = successor(s, 4)
        second, _ = successor(s, multiplier + 6)
        gain = Q(4, 3) * Q(s + 1, s) * max(
            refined_chain_bound(first, 3), chain_bound(second)
        )
        if 19 in support:
            # In these closures, s uniquely consumes the charged leaf 19.
            assert (s + 1) % 19 == 0
            gain *= Q(20, 19) / refined_chain_bound(19, 3)
        if base * Q(1025, 1024) * gain >= 2:
            surviving.append(s)
    assert surviving == [11, 23, 29, 47, 59, 149], surviving
    print(f"Possible exceptional suppliers: {surviving}.")



def check_149(starts, tail_factor):
    refined = prod(refined_chain_bound(p, 4) for p in starts) * tail_factor
    refined *= Q(16, 13) * refined_chain_bound(31, 4) * refined_chain_bound(127, 4)
    refined *= Q(12285, 12281)
    first, multiplier = successor(149, 4)
    second, _ = successor(149, multiplier + 6)
    assert (first, second) == (1489, 2383)
    refined *= Q(4, 3) * Q(150, 149) * max(
        refined_chain_bound(first, 4), chain_bound(second)
    )
    assert refined * (1 + Q(1, 5**6)) * (1 + Q(1, 2**14)) < 2
    assert (2**10 + 1) % 41 == 0 and prime(41) and 42 % 7 == 0
    assert (5**6 + 1) % 601 == 0 and prime(601) and 602 % 7 == 0
    print("Exceptional supplier 149 and the inherited a=10 and e=6 collisions verified.")



def main():
    check_inherited_collisions()
    check_binary_collisions()
    starts = set()
    j, qpower = 1, 5
    while 2 * qpower <= CUTOFF:
        k, shifted = 1, 2 * qpower
        while shifted <= CUTOFF:
            if (k + j) % 2 == 1 and prime(shifted - 1):
                starts.add(shifted - 1)
            k, shifted = k + 1, 2 * shifted
        j, qpower = j + 1, 5 * qpower

    # For 5^j <= CUTOFF/2, the sum over powers of 2 beyond the cutoff is
    # at most 4/(CUTOFF-2) per j. The higher j contribute <5/(CUTOFF-2).
    unseen_sum = Q(4 * (j - 1) + 5, CUTOFF - 2)
    paid = prod(refined_chain_bound(p, 3) for p in starts) / (1 - unseen_sum)
    mersenne = Q(16, 13) * refined_chain_bound(31, 3) * refined_chain_bound(127, 3)
    mersenne *= Q(12285, 12281)
    base = paid * mersenne * (1 + Q(1, 5**6))
    assert Q(4, 3) * Q(258, 257) * base * (1 + Q(1, 2**64)) < 2
    assert Q(4, 3) * Q(258, 257) * Q(514, 513) * base * Q(1025, 1024) < 2
    assert base * Q(1025, 1024) < 2
    check_special_suppliers(base)
    check_149(starts, 1 / (1 - unseen_sum))
    corrected = base * Q(513, 512)
    assert corrected < Q(3, 2)
    print(f"{len(starts)} charged leaves checked; corrected residual cap {float(corrected):.12f} < 1.5")
    print("Even binary exponent bounds checked for v2(a) >= 6 and for a special prime >= 257.")


if __name__ == "__main__":
    main()
