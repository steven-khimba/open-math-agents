#!/usr/bin/env python3
"""Exact independent exclusion for t=1, 23 <= q < 436 and 2 <= e <= (q-1)/11."""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt


def primes_through(limit):
    sieve = bytearray(b"\1") * (limit + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\0" * ((limit - p * p) // p + 1)
    return tuple(p for p in range(3, limit + 1, 2) if sieve[p])


PRIMES = primes_through(200_000)
SMALL_DIVISORS = tuple(p for p in PRIMES if p <= 211)


def odd_factors(n):
    while n % 2 == 0:
        n //= 2
    result = []
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            result.append(p)
            n //= p
    if n > 1:
        result.append(n)
    return result


SUCCESSORS = {p: odd_factors(p + 1) for p in PRIMES}


def core_closure(q, e):
    """Return known required ordinary primes, or None on a collision."""
    incoming = {3: 1, 5: 1}
    pending = []

    def collides(p):
        incoming[p] = incoming.get(p, 0) + 1
        if p == q:
            return incoming[p] > e
        if incoming[p] > 1:
            return True
        pending.append(p)
        return False

    for p in PRIMES:
        if pow(q, e, p) == p - 1:
            if collides(p) or pow(q, e, p * p) == p * p - 1:
                return None
    while pending:
        for p in SUCCESSORS[pending.pop()]:
            if collides(p):
                return None
    return incoming.keys()


def admissible(n, q):
    """Retain a superset of ordinary vertices beyond the forced 3 and 5."""
    return (
        n != q
        and n % 3 == 1
        and n % 5 != 4
        and all(n == p or n % p for p in SMALL_DIVISORS)
    )


def tail(p):
    return F(p + 1, p - 1)


@lru_cache(maxsize=100_000)
def chain(p, q, extra, depth):
    """Bound a chain starting at p when a mixed step needs a factor >= extra."""
    if depth == 0:
        return tail(p)
    best_parent = tail(2 * extra * p - 1)
    multiplier = 2
    while multiplier < 2 * extra:
        candidate = multiplier * p - 1
        if admissible(candidate, q):
            best_parent = max(best_parent, chain(candidate, q, extra, depth - 1))
        multiplier *= 4
    return F(p + 1, p) * best_parent


def case_bounds(q):
    """Return upper bounds before seed/core corrections and each absent prime."""
    mersenne_tail = F(12285, 12281)
    from_31 = F(256, 243)
    from_127 = F(512, 507)
    depth = 3
    cases = (
        (from_31 * from_127 * mersenne_tail, 7, 7),
        (F(8, 7) * tail(223) * from_31 * from_127 * mersenne_tail, 7, 13),
        (
            F(16, 13) * tail(min(128, 2 * q) * 13 - 1)
            * F(128, 127) * tail(4063) * mersenne_tail,
            7, 103,
        ),
        (F(16, 13) * chain(103, q, q, depth) * mersenne_tail, q, None),
    )
    omitted_excess = F(2 * q, (q - 1) ** 2) * (F(1, 2**22) + F(1, q**3))
    for mersenne_cap, extra, absent in cases:
        product = mersenne_cap / (1 - omitted_excess)
        for j in range(1, 4):
            for k in range(1, 23):
                p = 2**k * q**j - 1
                if admissible(p, q):
                    product *= chain(p, q, extra, depth)
        yield product, absent


def main():
    pairs = 0
    bound_checks = 0
    largest = (F(0), 0, 0)
    for q in PRIMES:
        if q < 23:
            continue
        if q >= 436:
            break
        bounds = tuple(case_bounds(q))
        for e in range(2, (q - 1) // 11 + 1):
            pairs += 1
            required = core_closure(q, e)
            if required is None:
                continue
            bound_checks += 1
            product = max(cap for cap, absent in bounds if absent not in required)
            corrected = product * (1 + F(1, 2**22)) * (1 + F(1, q**e))
            assert corrected < F(5, 4), (q, e, float(corrected))
            largest = max(largest, (corrected, q, e))
    assert (pairs, bound_checks) == (1370, 58)
    cap, q, e = largest
    print(f"{pairs} pairs excluded: {pairs - bound_checks} collisions, {bound_checks} bounds")
    print(f"Largest normalized bound {float(cap):.10f}, at q={q}, e={e}")


if __name__ == "__main__":
    main()
