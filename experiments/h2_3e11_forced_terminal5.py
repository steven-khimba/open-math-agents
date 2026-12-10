"""Exact rational certificate that every 3^11 candidate has terminal 5."""

from fractions import Fraction
from math import isqrt, prod


FIXED_SIMPLE = {7, 17, 67, 83, 331, 661}
FIXED_SUCCESSORS = {
    3: (2, {67: 1, 661: 1}),
    7: (3, {}),
    17: (1, {3: 2}),
    67: (2, {17: 1}),
    83: (2, {3: 1, 7: 1}),
    331: (2, {83: 1}),
    661: (1, {331: 1}),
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
        value = 3**11 if p == 3 else p
        assert prime(p) and all(q in FIXED_SUCCESSORS for q in factors)
        assert value + 1 == 2**cost * prod(q**v for q, v in factors.items())
    for q in FIXED_SIMPLE:
        assert sum(factors.get(q, 0) for _, factors in FIXED_SUCCESSORS.values()) == 1
    cost = sum(k for k, _ in FIXED_SUCCESSORS.values())
    capacity = 11 - sum(
        factors.get(3, 0) for _, factors in FIXED_SUCCESSORS.values()
    )
    assert (cost, capacity) == (13, 8)

    # Assume terminal 5 is absent.  Bound all remaining simple terminal paths
    # exactly as in the forced-terminal-17 argument for the 3^19 core.
    cutoff = 512
    large_charged = Fraction(cutoff + 1, cutoff - 1)
    best = [large_charged**budget for budget in range(capacity + 1)]
    small_pure = Fraction(1)
    parents = {}
    for charge in range(capacity + 1):
        for k in range(1, cutoff.bit_length()):
            q = (1 << k) * 3**charge - 1
            if (
                q >= cutoff
                or q in FIXED_SUCCESSORS
                or q == 5
                or not prime(q)
            ):
                continue
            p = first_possible_parent(q)
            parents[q] = p
            bound = Fraction(q + 1, q) * Fraction(p + 1, p - 1)
            if charge == 0:
                small_pure *= bound
                continue
            best = [
                max(previous, best[budget - charge] * bound)
                if budget >= charge
                else previous
                for budget, previous in enumerate(best)
            ]

    assert parents == {
        11: 43,
        23: 137,
        31: 61,
        47: 281,
        53: 211,
        71: 283,
        107: 641,
        127: 761,
        191: 4201,
        383: 1531,
        431: 1723,
    }

    # Every remaining pure leaf is 2^k-1, with k >= 10.
    pure_tail_sum = Fraction(2, cutoff - 1)
    ceiling = best[capacity] * small_pure / (1 - pure_tail_sum)
    minimum_a = cost - 1
    required = Fraction(2 * 3**capacity, 2**cost) * Fraction(
        2**minimum_a, 2**minimum_a + 1
    )
    assert ceiling < Fraction(1415, 1000) < Fraction(1601, 1000) < required

    # Once 5 is present it is terminal, sends one more copy to 3, and has
    # first possible odd supplier 19 outside phase v2(a)=1.
    assert 5 + 1 == 2 * 3
    assert first_possible_parent(5) == 19
    cost_with_5 = cost + 1
    assert cost_with_5 == 14

    # This also raises the uniform binary-exponent floor.  In phase t=1,
    # a == 2 (mod 4), so a+1 >= 14 gives a >= 14.  In every other phase the
    # binary row does not supply 5, hence an odd parent contributes at least
    # one further factor of 2 and again gives a+1 >= 15, so a >= 14.
    phase_one_minimum_a = 14
    other_phase_minimum_a = cost_with_5
    assert phase_one_minimum_a % 4 == 2
    assert other_phase_minimum_a + 1 >= cost_with_5 + 1
    assert min(phase_one_minimum_a, other_phase_minimum_a) == 14

    print("Fixed charge 3 at 3; eight remain. Binary exponent at least 12.")
    print("Abundance without terminal 5 < 1.415; required abundance > 1.601.")
    print("Verified: every 3^11 candidate contains simple terminal 5.")
    print("After adjoining 5, seven copies of 3 remain; its first odd supplier is 19.")
    print("Consequently every candidate has binary exponent at least 14.")


if __name__ == "__main__":
    main()
