#!/usr/bin/env python3
"""Certify residue exclusions for neutral odd-support cyclotomic packets."""

from functools import lru_cache
from math import gcd, isqrt, prod
import sys

BASE_DIVISORS = (5, 7, 11, 13, 17, 31, 41, 61, 151, 241, 331, 1321, 61681, 4562284561)
BASE_COUNTS = {12: 15, 28: 11, 40: 13, 48: 5, 52: 5, 60: 13, 72: 15,
               88: 11, 100: 11, 108: 5, 112: 7}
HALF_COUNTS = ((240, 48, 101), (480, 80, 170), (960, 150, 292))
SEVEN_DIVISORS = (3, 5, 7, 11, 13, 17, 29, 31, 41, 43, 61, 71, 113, 127,
                  151, 211, 241, 281, 331, 337, 421, 1321, 1429, 3361, 5419)


def count_survivors(exponent, modulus, cutoff, minimum_exponent, check_small_exponents):
    """Enumerate all possible linear path prefixes with exact upward-rounded tails."""
    scale = 1 << cutoff
    lower = scale - (1 << max(0, cutoff + 1 - minimum_exponent))
    upper = scale - 1
    powers = [pow(2, k, modulus) for k in range(cutoff + 1)]
    y = pow(2, exponent, modulus)
    root = {}
    for position in range(1, cutoff + 1, 2):
        if check_small_exponents and ((exponent + position) % 3 == 0
                                      or (exponent + position) % 5 == 0):
            continue
        residue = (powers[position] * y - 1) % modulus
        if gcd(residue, modulus) == 1:
            root[position] = residue

    new_root_tails = [0] * (cutoff + 2)
    new_root_tails[cutoff + 1] = 2
    for position in range(cutoff, 0, -1):
        root_mass = 1 << (cutoff - position + 1) if position in root else 0
        new_root_tails[position] = new_root_tails[position + 1] + root_mass

    @lru_cache(maxsize=None)
    def new_parent(path, position):
        last, residue = path
        gap = position - last
        if gap % 2 == 0:
            return None
        next_residue = (powers[gap] * residue - 1) % modulus
        return next_residue if gcd(next_residue, modulus) == 1 else None

    @lru_cache(maxsize=None)
    def path_tail(position, path):
        for k in range(position, cutoff + 1):
            residue = new_parent(path, k)
            if residue is None:
                continue
            term = 1 << (cutoff - k)
            return (8 * term + 6) // 7 if residue % 5 == 3 else 2 * term
        return 1

    visits = 0
    survivors = 0

    def visit(position, paths, mass):
        nonlocal visits, survivors
        visits += 1
        cap = new_root_tails[position] + sum(path_tail(position, path) for path in paths)
        if mass > upper or mass + cap < lower:
            return
        if position > cutoff:
            survivors += 1
            return
        term = 1 << (cutoff - position)
        next_paths = []

        def choose(index, added):
            if added > upper:
                return
            if index == len(paths):
                visit(position + 1, tuple(next_paths), added)
                if position in root:
                    next_paths.append((position, root[position]))
                    visit(position + 1, tuple(next_paths), added + term)
                    next_paths.pop()
                return
            path = paths[index]
            next_paths.append(path)
            choose(index + 1, added)
            next_paths.pop()
            residue = new_parent(path, position)
            if residue is not None:
                next_paths.append((position, residue))
                choose(index + 1, added + term)
                next_paths.pop()

        choose(0, mass)

    if 1 in root:
        visit(2, ((1, root[1]),), scale // 2)
    return visits, survivors


def odd_primes_through(limit):
    is_prime = bytearray(b"\x01") * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if is_prime[p]:
            count = 1 + (limit - p*p) // p
            is_prime[p*p::p] = b"\x00" * count
    return [p for p in range(3, limit + 1, 2) if is_prime[p]]


def combined_small_prime_checks():
    base = 23677715181120
    small_primes = odd_primes_through(1_000_000)
    old = set(p for p in small_primes if pow(2, base, p) == 1)
    first_old = sorted(old)[:80]
    for limit, cutoff, new_primes in (
        (100_000, 260, (19, 37, 43, 89)),
        (1_000_000, 520, (31, 47, 59, 67, 71, 73, 79, 97)),
    ):
        for r in new_primes:
            period = base * r
            divisors = first_old + [p for p in small_primes if p <= limit
                                    and p not in old and pow(2, period, p) == 1]
            assert max(divisors).bit_length() < base
            modulus = prod(divisors)
            assert pow(2, period, modulus) == 1
            results = [count_survivors(base * k, modulus, cutoff, base, False)
                       for k in range(1, r)]
            assert all(survivors == 0 for _, survivors in results)
            print(f"Combined mod {r}: {len(results)} residue classes, "
                  f"{sum(visits for visits, _ in results)} visits, zero survivors.", flush=True)


def second_combined_stage():
    base = 14572027423712539915484745944028480
    small_primes = odd_primes_through(2_000_000)
    old = set(p for p in small_primes if pow(2, base, p) == 1)
    first_old = sorted(old)[:80]
    for r in (61, 83, 113, 127):
        period = base * r
        moduli = {}
        def modulus_for(limit):
            if limit not in moduli:
                divisors = first_old + [p for p in small_primes if p <= limit
                                        and p not in old and pow(2, period, p) == 1]
                assert max(divisors).bit_length() < base
                modulus = prod(divisors)
                assert pow(2, period, modulus) == 1
                moduli[limit] = modulus
            return moduli[limit]

        results = []
        for k in range(1, r):
            if (r, k) == (83, 80):
                cutoff, limit = 1800, 2_000_000
            elif (r, k) == (61, 38) or (r == 83 and k in (24, 36, 56, 61, 67)):
                cutoff, limit = 1000, 1_000_000
            else:
                cutoff, limit = 520, 200_000
            results.append(count_survivors(base * k, modulus_for(limit), cutoff, base, False))
        assert all(survivors == 0 for _, survivors in results)
        print(f"Second combined mod {r}: {len(results)} residue classes, "
              f"{sum(visits for visits, _ in results)} visits, zero survivors.", flush=True)


def third_combined_stage():
    base = 1058790587218628317236216605323457003538240
    small_primes = odd_primes_through(1_000_000)
    old = set(p for p in small_primes if pow(2, base, p) == 1)
    first_old = sorted(old)[:80]
    for r in (101, 103, 107, 109):
        period = base * r
        divisors = first_old + [p for p in small_primes if p not in old and pow(2, period, p) == 1]
        modulus = prod(divisors)
        assert pow(2, period, modulus) == 1
        results = [count_survivors(base * k, modulus, 1000, base, False)
                   for k in range(1, r)]
        assert all(survivors == 0 for _, survivors in results)
        print(f"Third combined mod {r}: {len(results)} residue classes, "
              f"{sum(visits for visits, _ in results)} visits, zero survivors.", flush=True)


def check_mod120():
    small_limit = 33
    modulus = prod(BASE_DIVISORS)
    assert pow(2, 120, modulus) == 1 and max(BASE_DIVISORS) < 2**small_limit
    possible = {a for a in range(0, 120, 4) if (a+1) % 3 and (a+1) % 5 and a % 5 != 1}
    assert possible == {0, *BASE_COUNTS}
    for residue, expected in BASE_COUNTS.items():
        assert count_survivors(residue, modulus, 14, small_limit, True) == (expected, 0)
    for a, expected in ((12, 15), (28, 11)):
        small_modulus = prod(d for d in BASE_DIVISORS if d < 2**a)
        assert count_survivors(a, small_modulus, 14, a, True) == (expected, 0)
    print("Checked the nonzero mod 120 classes, including the small exponents 12 and 28.")


def main():
    sys.setrecursionlimit(10_000)
    check_mod120()
    for period, cutoff, expected in HALF_COUNTS:
        half = period // 2
        assert half >= cutoff + 1 and period % 4 == 0
        modulus = (1 << period) - 1
        assert count_survivors(half, modulus, cutoff, half, False) == (expected, 0)
    modulus = prod(SEVEN_DIVISORS)
    assert pow(2, 840, modulus) == 1 and max(SEVEN_DIVISORS) < 2**120
    seven_counts = [count_survivors(120 * r, modulus, 20, 120, True) for r in range(1, 7)]
    assert all(survivors == 0 for _, survivors in seven_counts)
    for r, cutoff in ((11, 80), (13, 80), (17, 200),
                      (23, 200), (29, 240), (41, 240), (53, 240)):
        period = 120 * r
        modulus = (1 << period) - 1
        results = [count_survivors(120 * k, modulus, cutoff, period, False)
                   for k in range(1, r)]
        assert all(survivors == 0 for _, survivors in results)
        print(f"Mod {r} visit counts:", [visits for visits, _ in results])
    print("Checked the nonzero mod 120 classes, three doubling exclusions, and eight odd prime multipliers.")
    print("Mod 7 visit counts:", [visits for visits, _ in seven_counts])
    combined_small_prime_checks()
    second_combined_stage()
    third_combined_stage()
    forced = tuple(odd_primes_through(127))
    assert len(forced) == 30
    assert 128 * prod(forced) == 256926524117314316102044236737666888745336655854720
    assert 3**len(forced) - 1 == 205891132094648
    fermat = 2**64 + 1
    assert pow(2, 64, fermat) == fermat - 1
    assert (1 - 2**128) % fermat == 0



if __name__ == "__main__":
    if sys.argv[1:] == ["--mod120-only"]:
        check_mod120()
    elif not sys.argv[1:]:
        main()
    else:
        raise SystemExit("usage: neutral-packet-residue-check.py [--mod120-only]")
