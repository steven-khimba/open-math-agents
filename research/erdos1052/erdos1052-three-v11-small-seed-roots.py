"""Exclude small binary-seed primes for the sole repeated core 3^11."""

import importlib.util
from math import isqrt
from pathlib import Path


BOUND = 1_000_000_000


def load_seed_certificate():
    path = Path(__file__).with_name("erdos1052-three-v11-seed.py")
    spec = importlib.util.spec_from_file_location("seed_certificate", path)
    seed = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(seed)
    return seed


def prime_candidates(seed, bound):
    # The flag at index k records whether 32*k+1 still could be prime.
    size = (bound - 1) // 32 + 1
    flags = bytearray([1]) * size
    flags[0] = 0
    for p in range(3, isqrt(bound) + 1, 2):
        if not seed.certified_prime(p):
            continue
        start = -pow(32, -1, p) % p
        if 32 * start + 1 == p:
            start += p
        flags[start::p] = bytes(len(range(start, size, p)))
    return (32 * k + 1 for k, prime in enumerate(flags) if prime)


def odd_order_divisor(q, odd_part, prime_factors):
    """Return d with ord_q(2) = 16*d given 2**(8*odd_part) == -1 mod q."""
    d = odd_part
    for p in prime_factors:
        while d % p == 0 and pow(2, 8 * (d // p), q) == q - 1:
            d //= p
    return d


def has_excluded_divisor(d, prime_factors, excluded):
    if d in excluded:
        return True
    divisors = [1]
    for p in prime_factors:
        smaller = tuple(divisors)
        power = p
        while d % power == 0:
            divisors.extend(t * power for t in smaller)
            power *= p
    return not excluded.isdisjoint(divisors)


def check_next_exponent(seed, sole_core, adaptive):
    assert 229 in adaptive
    witness = 1835550529
    seed.check_path(199, (witness,))
    fixed, _, _ = sole_core.forced_closure(3, 11, seed=257)
    assert 11 in fixed and (witness + 1) % 11 == 0
    forbidden = seed.FORBIDDEN_ODD_DIVISORS + (199, 229)
    assert next(m for m in range(3, 242, 2) if all(m % d for d in forbidden)) == 241


def verify():
    seed = load_seed_certificate()
    sole_core = seed.load_sole_core()
    inherited = set(seed.FORBIDDEN_ODD_DIVISORS)
    collisions = {}
    adaptive = {}

    for q in prime_candidates(seed, BOUND):
        if q == 257:
            continue
        even_multiple = q - 1
        odd_part = even_multiple // (even_multiple & -even_multiple)
        if pow(2, 8 * odd_part, q) != q - 1:
            continue
        prime_factors = sole_core.factor_counts(odd_part)
        d = odd_order_divisor(q, odd_part, prime_factors)
        if has_excluded_divisor(d, prime_factors, inherited):
            continue

        closure = sole_core.forced_closure(3, 11, seed=257 * q)
        if closure is None:
            collisions[d] = q
        else:
            adaptive[d] = sole_core.exclude_large_a(
                3, 11, closure, minimum=128, max_horizon=10**17
            )
        # Any odd multiple of d would force this same q.
        inherited.add(d)

    assert adaptive[863] == (18694, 3799023677459432)
    assert adaptive[739] == (143, 4783560733)
    assert adaptive[4521971] == (107077, 1328932907071226)
    states = sum(count for count, _ in adaptive.values())
    assert (len(collisions), len(adaptive), states) == (147424, 536, 157128)
    check_next_exponent(seed, sole_core, adaptive)
    print(f"Excluded every seed prime through {BOUND:,} except 257.")
    print(f"New odd-part divisors excluded by closure: {len(collisions):,}.")
    print(f"New odd-part divisors excluded by adaptive search: {len(adaptive):,}.")
    print(f"Adaptive states visited: {states:,}.")
    print("The dyadic exponent is at least 1,928.")


if __name__ == "__main__":
    verify()
