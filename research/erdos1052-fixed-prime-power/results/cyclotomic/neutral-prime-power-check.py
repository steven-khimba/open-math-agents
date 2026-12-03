#!/usr/bin/env python3
"""Check the exact constants and the mod 5 cutoff for neutral ℓ=5 packets."""

from fractions import Fraction as Q
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def next_states(states, position):
    for state in states:
        for path, (previous, residue) in enumerate(state):
            gap = position - previous
            if gap % 2 == 0:
                continue
            new_residue = (pow(2, gap, 5) * residue - 1) % 5
            if new_residue:
                updated = list(state)
                updated[path] = (position, new_residue)
                yield tuple(updated)


def main():
    branch_cap = Q(1, 3) / ((1 - Q(1, 16)) * (1 - Q(1, 32)))
    assert branch_cap == Q(512, 1395)
    assert Q(3, 2) + branch_cap + Q(1, 16**3) < 2

    assert pow(2, 2, 5) == 4 and (5 + 1) % 3 == 0
    assert ((2**10 + 1) // (2**2 + 1)) % 5 == 0
    seed = (2**20 + 1) // (2**4 + 1)
    chain = (seed, 30841, 2203, 29)
    assert seed == 61681 and all(prime(p) for p in chain)
    assert all((p + 1) % child == 0 for p, child in zip(chain, chain[1:]))
    assert (chain[-1] + 1) % 3 == 0
    assert pow(2, 4, 13) == 3 and (32 * 3 - 31) % 13 == 0

    states = [((2, 1), (3, 2))]
    for position, expected in (
        (4, ((2, 1), (4, 3))),
        (5, ((5, 2), (4, 3))),
        (6, ((6, 3), (4, 3))),
        (7, ((6, 3), (7, 3))),
    ):
        states = list(next_states(states, position))
        assert states == [expected]
    assert list(next_states(states, 8)) == []
    print("Checked the exact deficit bound, small cases, and the empty mod 5 continuation at position 8.")


if __name__ == "__main__":
    main()
