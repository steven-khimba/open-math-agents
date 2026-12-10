"""Exact rational certificate that a 3^19 candidate has terminal 17."""
from fractions import Fraction
from math import isqrt, prod


FIXED_SIMPLE = {5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917}
FIXED_SUCCESSORS = {
    3: (2, {2851: 1, 101917: 1}),
    5: (1, {3: 1}),
    7: (3, {}),
    11: (2, {3: 1}),
    13: (1, {7: 1}),
    23: (3, {3: 1}),
    31: (5, {}),
    131: (2, {3: 1, 11: 1}),
    389: (1, {3: 1, 5: 1, 13: 1}),
    2851: (2, {23: 1, 31: 1}),
    101917: (1, {131: 1, 389: 1}),
}


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def first_possible_parent(q):
    for k in range(1, 1000):
        p = 2 * k * q - 1
        if p in FIXED_SIMPLE or k % q == 0:
            continue
        if any((p + 1) % r == 0 for r in FIXED_SIMPLE):
            continue
        if prime(p):
            return p
    raise AssertionError(f"no parent bound found for {q}")


def main():
    assert set(FIXED_SUCCESSORS) == FIXED_SIMPLE | {3}
    for p, (cost, factors) in FIXED_SUCCESSORS.items():
        value = p**19 if p == 3 else p
        assert prime(p) and all(q in FIXED_SUCCESSORS for q in factors)
        assert value + 1 == 2**cost * prod(q**v for q, v in factors.items())
    for q in FIXED_SIMPLE:
        assert sum(factors.get(q, 0) for _, factors in FIXED_SUCCESSORS.values()) == 1
    cost = sum(k for k, _ in FIXED_SUCCESSORS.values())
    capacity = 19 - sum(factors.get(3, 0) for _, factors in FIXED_SUCCESSORS.values())
    assert (cost, capacity) == (23, 14)

    cutoff = 512
    large_charged = Fraction(cutoff + 1, cutoff - 1)
    best = [large_charged**budget for budget in range(capacity + 1)]
    small_pure = Fraction(1)
    for charge in range(capacity + 1):
        for k in range(1, cutoff.bit_length()):
            q = (1 << k) * 3**charge - 1
            if q >= cutoff or q in FIXED_SUCCESSORS or q == 17 or not prime(q):
                continue
            p = first_possible_parent(q)
            bound = Fraction(q + 1, q) * Fraction(p + 1, p - 1)
            if charge == 0:
                small_pure *= bound
                continue
            best = [
                max(previous, best[budget - charge] * bound)
                if budget >= charge else previous
                for budget, previous in enumerate(best)
            ]

    # Every remaining pure leaf is 2^k-1, with k >= 10.
    # Sum 1/(2^(k-1)-1) using a geometric majorant.
    pure_tail_sum = Fraction(2, cutoff - 1)
    ceiling = best[capacity] * small_pure / (1 - pure_tail_sum)
    minimum_a = cost - 1
    required = Fraction(2 * 3**capacity, 2**cost) * Fraction(
        2**minimum_a, 2**minimum_a + 1,
    )
    assert ceiling < Fraction(1134, 1000) < Fraction(1140, 1000) < required
    print("Fixed charge 5 at 3; 14 remain. Binary exponent at least 22.")
    print("Abundance without terminal 17 < 1.134; required abundance > 1.140.")
    print("Verified: every 3^19 candidate contains simple terminal 17.")


if __name__ == "__main__":
    main()
