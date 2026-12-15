#!/usr/bin/env python3
"""Replay the fixed 1777 -> {7, 127} residue-seven seed fork."""

from fractions import Fraction
from math import isqrt


ROOT = 1777
HALF_ORDER = 37


def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def valuation(n: int, prime: int) -> int:
    result = 0
    while n % prime == 0:
        result += 1
        n //= prime
    return result


def seed_valuation_modular(m: int) -> int:
    """Compute v_1777(2^(37m)+1) without constructing that integer."""
    expected = 1 + valuation(m, ROOT)
    modulus = ROOT ** (expected + 1)
    residue = (pow(2, HALF_ORDER * m, modulus) + 1) % modulus
    assert residue % (ROOT**expected) == 0
    assert residue % (ROOT ** (expected + 1)) != 0
    return expected


def main() -> None:
    assert all(is_prime_trial(p) for p in (7, 127, ROOT))

    seed = 2**HALF_ORDER + 1
    assert seed == 3 * ROOT * 25_781_083
    assert valuation(seed, ROOT) == 1

    assert pow(2, HALF_ORDER, ROOT) == ROOT - 1
    assert pow(2, 1, ROOT) != 1
    assert pow(2, 2, ROOT) != 1
    assert pow(2, HALF_ORDER, ROOT) != 1
    assert pow(2, 2 * HALF_ORDER, ROOT) == 1

    successors = {
        ROOT: (1, (7, 127)),
        7: (3, ()),
        127: (7, ()),
    }
    assert ROOT + 1 == 2 * 7 * 127
    assert 7 + 1 == 2**3
    assert 127 + 1 == 2**7
    assert sum(cost for cost, _ in successors.values()) == 11
    assert 2**10 < ROOT < 2**11

    abundance = Fraction(ROOT + 1, ROOT) * Fraction(8, 7) * Fraction(128, 127)
    assert ROOT * abundance == 2**11

    rows = tuple(successors)
    assert all(row % 15 == 7 for row in rows)
    assert sum(row % 15 == 7 for row in rows) % 2 == 1
    assert sum(1 if row % 15 == 1 else 3 if row % 15 == 13 else 0 for row in rows) % 4 == 0
    assert all((row + 1) % 3 and (row + 1) % 5 for row in rows)

    examples = []
    for phase in (5, 7):
        checked = 0
        t = 0
        while checked < 1000:
            m = phase + 12 * t
            t += 1
            if m % ROOT == 0:
                continue
            a = HALF_ORDER * m
            assert m % 2 == 1 and m % 3 != 0
            assert a % 12 == phase
            assert seed_valuation_modular(m) == 1
            checked += 1
        examples.append((phase, HALF_ORDER * phase))

    for m in (1, ROOT, ROOT**2, 5 * ROOT, 7 * ROOT**2):
        assert seed_valuation_modular(m) == 1 + valuation(m, ROOT)

    print(
        "fixed residue-seven fork verified:",
        f"root={ROOT}",
        "order=74",
        "rows=(1777,7,127)",
        "cost=11",
        f"first_phase_examples={examples}",
    )


if __name__ == "__main__":
    main()
